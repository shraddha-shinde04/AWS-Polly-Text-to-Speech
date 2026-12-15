import os
import streamlit as st
import boto3
from botocore.exceptions import BotoCoreError, ClientError, NoCredentialsError

st.set_page_config(page_title="Polly Text-to-Speech Studio", page_icon="🔊", layout="centered")
st.title("🔊 Polly Text-to-Speech Studio")
st.caption("Convert text into natural-sounding speech using Amazon Polly.")

with st.sidebar:
    st.header("AWS configuration")
    region = st.text_input("AWS Region", value=os.getenv("AWS_DEFAULT_REGION", "us-east-1"))
    profile = st.text_input("AWS profile (optional)", value=os.getenv("AWS_PROFILE", ""))
    st.info("Credentials are read from your AWS profile or environment. Never paste access keys into this app.")

text = st.text_area(
    "Enter text to convert",
    value="Hello! Welcome to the Amazon Polly Text-to-Speech Studio. This application converts written text into spoken audio.",
    height=160,
    max_chars=6000,
)
col1, col2 = st.columns(2)
with col1:
    voice_id = st.selectbox("Voice", ["Joanna", "Matthew", "Amy", "Brian", "Kajal", "Raveena"])
with col2:
    engine = st.selectbox("Engine", ["standard", "neural"])

output_format = st.selectbox("Audio format", ["mp3", "ogg_vorbis", "pcm"], index=0)

if st.button("Generate speech", type="primary", disabled=not text.strip()):
    try:
        session_args = {"region_name": region}
        if profile.strip():
            session_args["profile_name"] = profile.strip()
        session = boto3.Session(**session_args)
        polly = session.client("polly")
        response = polly.synthesize_speech(
            Text=text.strip(),
            OutputFormat=output_format,
            VoiceId=voice_id,
            Engine=engine,
        )
        audio_bytes = response["AudioStream"].read()
        st.success("Speech generated successfully.")
        mime = {"mp3": "audio/mpeg", "ogg_vorbis": "audio/ogg", "pcm": "audio/pcm"}[output_format]
        st.audio(audio_bytes, format=mime)
        st.download_button(
            "Download audio",
            data=audio_bytes,
            file_name=f"polly_speech.{ {'mp3':'mp3','ogg_vorbis':'ogg','pcm':'pcm'}[output_format] }",
            mime=mime,
        )
    except (NoCredentialsError, BotoCoreError, ClientError) as exc:
        st.error(f"AWS request failed: {exc}")
    except Exception as exc:
        st.error(f"Unexpected error: {exc}")

st.divider()
st.markdown("**How it works:** Streamlit collects text and voice settings, Boto3 calls `SynthesizeSpeech`, and the app returns the audio stream for playback and download.")
