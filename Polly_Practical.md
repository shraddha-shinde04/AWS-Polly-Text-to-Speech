# Practical: Text-to-Speech using Amazon Polly

## Aim
To convert user-provided text into spoken audio using Amazon Polly and download the generated audio file.

## Theory
Amazon Polly is a managed AWS text-to-speech service. It uses deep learning technologies to synthesize natural-sounding speech from text. Applications call Polly through the AWS Console, AWS CLI, or an AWS SDK. This project uses Python Boto3 and the `SynthesizeSpeech` API operation.

## Real-life applications
1. Accessibility: read digital content aloud for people with visual impairments.
2. E-learning: generate narration for lessons and study material.
3. Customer support: provide spoken responses in automated phone or help systems.
4. Content production: create narration for presentations and instructional videos.
5. Navigation: generate spoken directions and alerts.

## Requirements
- AWS account and an IAM identity configured locally.
- Python 3.10 or later.
- AWS CLI (recommended) and Boto3.
- Streamlit for the web interface.
- Internet connectivity.

## Procedure
1. Sign in to AWS and open IAM.
2. Create or select a dedicated IAM identity for this project.
3. Attach a policy allowing `polly:SynthesizeSpeech`. Do not use root credentials.
4. Install and configure AWS CLI on the computer using the approved IAM identity or a named profile.
5. Create and activate a Python virtual environment.
6. Install dependencies using `pip install -r requirements.txt`.
7. Run `streamlit run app.py`.
8. Enter text in the application.
9. Select a supported voice, engine, and audio format for the chosen AWS Region.
10. Click **Generate speech**.
11. Listen to the generated audio and click **Download audio** to save it.
12. Capture screenshots of the app input, generated audio player, and downloaded file for the practical record.

## Output
The application displays an audio player containing synthesized speech and provides a download button for the selected output format. Attach actual screenshots and the generated audio file separately; do not claim a successful AWS run until it has been tested with an AWS account.

## Conclusion
The project demonstrates how Amazon Polly can convert text into speech through the Boto3 SDK. It provides a simple interface for selecting a voice and audio format, listening to synthesized speech, and downloading the result.

## Troubleshooting
- **Unable to locate credentials:** configure an AWS profile or environment credentials.
- **AccessDeniedException:** check that the identity has `polly:SynthesizeSpeech`.
- **Engine/voice mismatch:** select a voice that supports the selected engine in the chosen Region.
- **Region issue:** choose a Region where the selected voice/engine is available.
- **Throttling or service errors:** retry after a short delay and check service quotas.

## Security and cost notes
Never place AWS access keys in Python source code, Streamlit inputs, screenshots, or Git commits. Polly synthesis is usage-based; check current pricing and account Free Tier terms before running the project.
