# Voice Input Configuration

## Overview

AI Life OS supports voice input for creating tasks and interacting with the AI assistant. Voice recognition is handled using the Web Speech API in the browser.

## How It Works

1. User clicks the microphone button or uses a keyboard shortcut
2. Browser requests microphone permission
3. Speech is captured and converted to text using the Web Speech API
4. Text is sent to the backend for processing (task creation or AI chat)

## Browser Support

The Web Speech API is supported in:
- Chrome (desktop and mobile)
- Edge
- Safari (limited support)
- Firefox (limited support)

## Configuration

### Frontend

No additional configuration is needed for basic voice input. The Web Speech API is a browser-native feature.

### Backend Voice Processing

The backend can process voice commands for:
- Creating tasks: "Add a task to buy groceries tomorrow"
- Setting reminders: "Remind me to call the dentist at 3 PM"
- Asking questions: "What tasks do I have today?"

## Usage

### Basic Voice Input

1. Click the microphone icon in the task input area
2. Speak your command clearly
3. The transcription will appear in real-time
4. Click stop or pause speaking to submit

### Voice Commands

Supported command patterns:
- "Create a task [description]"
- "Add [task name] to [project name]"
- "Set priority to [high/medium/low]"
- "Due [date]"
- "Remind me to [action] at [time]"

## Troubleshooting

### Microphone Not Working
- Ensure browser has microphone permission
- Check system audio settings
- Try a different browser (Chrome recommended)

### Poor Recognition Quality
- Speak clearly and at a moderate pace
- Reduce background noise
- Use a headset microphone for better results

### "Speech recognition not supported"
- Update your browser to the latest version
- Try Chrome if using a different browser
- Check that the page is served over HTTPS (required for Speech API)

## Privacy

- Audio is processed by the browser's built-in speech recognition
- No audio data is sent to our servers
- Only the transcribed text is transmitted to the backend
- Users can disable voice features in settings

## Future Enhancements

- Offline voice recognition support
- Custom wake word detection
- Multi-language support
- Voice response (text-to-speech for AI assistant)
