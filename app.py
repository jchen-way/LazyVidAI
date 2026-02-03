import streamlit as st
import tempfile
import os
from main import process_video_pipeline

def main():
    st.set_page_config(
        page_title="Video Insights AI", 
        layout="wide"
    )

    st.title("LazyVidAI")
    st.markdown("Upload a video to generate a summary or full text transcript.")

    # Sidebar Settings
    with st.sidebar:
        st.header("Configuration")
        
        # 1. Length Control
        st.subheader("Summary Settings")
        length_choice = st.select_slider(
            "Summary Detail Level",
            options=["Short", "Medium", "Long"],
            value="Medium",
            help="Determines the length and detail of the generated summary."
        )
        
        # Map user choice to (min_length, max_length)
        length_map = {
            "Short": (100, 200),
            "Medium": (200, 500),
            "Long": (400, 1000)
        }
        min_len, max_len = length_map[length_choice]

        # Chunking Toggle
        use_chunking = st.checkbox(
            "Enable Chunking", 
            value=True, 
            help="Splits long text into smaller parts before summarizing. Recommended for videos > 2 minutes."
        )

        st.divider()

        # 2. Model Settings
        st.subheader("Model Settings")
        model_size = st.selectbox(
            "Whisper Model Size", 
            ["base", "small", "medium"], 
            index=0
        )
        summarizer_model = st.text_input(
            "Summarizer Model", 
            value="facebook/bart-large-cnn"
        )

    # File Upload
    uploaded_file = st.file_uploader("Choose a video...", type=["mp4", "mov", "avi", "mkv"])

    # Initialize Session State
    if 'processing_results' not in st.session_state:
        st.session_state.processing_results = None

    if uploaded_file is not None:
        # Save temp file
        tfile = tempfile.NamedTemporaryFile(delete=False, suffix=".mp4")
        tfile.write(uploaded_file.read())
        tfile.close()
        video_path = tfile.name

        st.video(video_path)

        # Processing
        if st.button("Analyze Video", use_container_width=True):
            with st.spinner("Processing video... this may take a moment."):
                try:
                    results = process_video_pipeline(
                        video_path=video_path,
                        model_size=model_size,
                        summarizer_model=summarizer_model,
                        min_length=min_len,
                        max_length=max_len,
                        use_chunking=use_chunking,
                        generate_summary=True,
                        generate_transcript=True
                    )
                    st.session_state.processing_results = results
                    st.success("Analysis Complete!")
                except Exception as e:
                    st.error(f"An error occurred: {e}")
                finally:
                    if os.path.exists(video_path):
                        os.remove(video_path)

        # Results Display
        if st.session_state.processing_results:
            results = st.session_state.processing_results
            
            st.divider()
            tab_summary, tab_transcript = st.tabs(["Summary", "Full Transcript"])
            
            with tab_summary:
                st.subheader(f"Video Summary ({length_choice})")
                st.write(results.get('summary', "No summary generated."))
                st.download_button(
                    label="Download Summary",
                    data=results.get('summary', ""),
                    file_name="summary.txt"
                )

            with tab_transcript:
                st.subheader("Full Transcript")
                st.text_area("Content", results.get('transcript', ""), height=400)
                st.download_button(
                    label="Download Transcript",
                    data=results.get('transcript', ""),
                    file_name="transcript.txt"
                )

if __name__ == "__main__":
    main()