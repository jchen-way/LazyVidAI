import os
import logging
from typing import Dict, Optional
from transcriber import extract_audio, transcribe_audio 
from summarizer import summarize_text
from utils import chunked_summarize

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

"""
Orchestrates the video processing pipeline with configurable summary length and chunking.
"""
def process_video_pipeline(
    video_path: str, 
    model_size: str = "base",
    summarizer_model: str = "facebook/bart-large-cnn",
    min_length: int = 30,
    max_length: int = 150,
    use_chunking: bool = True,
    generate_summary: bool = True,
    generate_transcript: bool = True
) -> Dict[str, Optional[str]]:
    
    results = {}
    audio_path = f"{os.path.splitext(video_path)[0]}_temp.wav"
    
    try:
        # 1. Extract Audio
        logger.info("Extracting audio...")
        extract_audio(video_path, audio_path)
        
        # 2. Transcribe
        logger.info(f"Transcribing with model: {model_size}...")
        transcript = transcribe_audio(audio_path, model_size=model_size)
        
        if generate_transcript:
            results['transcript'] = transcript
            
        # 3. Summarize
        if generate_summary:
            logger.info(f"Generating summary (Min: {min_length}, Max: {max_length}, Chunking: {use_chunking})...")
            
            # Helper for the final summarization (respects user's length choice)
            def custom_summarizer(text_chunk):
                return summarize_text(
                    text_chunk, 
                    model_name=summarizer_model,
                    min_length=min_length,
                    max_length=max_length
                )

            # Only use chunking if enabled AND text is long enough
            if use_chunking and len(transcript) > 2000:
                # Helper for intermediate chunks (keeps them concise)
                def chunk_summarizer(text_chunk):
                    return summarize_text(
                        text_chunk, 
                        model_name=summarizer_model,
                        max_length=300,
                        min_length=100
                    )
                    
                summary = chunked_summarize(
                    text=transcript,
                    chunk_summarize_func=chunk_summarizer,
                    final_summarize_func=custom_summarizer,
                    max_chunk_size=2000
                )
            else:
                # Single pass summarization
                summary = custom_summarizer(transcript)
            
            results['summary'] = summary
            
    except Exception as e:
        logger.error(f"Pipeline error: {e}")
        raise e
        
    finally:
        if os.path.exists(audio_path):
            os.remove(audio_path)
            
    return results