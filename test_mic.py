import speech_recognition as sr

print("=== Microphone Diagnostic ===\n")

# List devices
try:
    import pyaudio
    p = pyaudio.PyAudio()
    print(f"PyAudio OK - {p.get_device_count()} audio devices\n")
    print("Input devices:")
    for i in range(p.get_device_count()):
        info = p.get_device_info_by_index(i)
        if info["maxInputChannels"] > 0:
            print(f"  [{i}] {info['name']}")
    p.terminate()
except Exception as e:
    print(f"PyAudio ERROR: {e}")

print()
try:
    mics = sr.Microphone.list_microphone_names()
    print(f"SpeechRecognition sees {len(mics)} microphones:")
    for i, name in enumerate(mics):
        print(f"  [{i}] {name}")
except Exception as e:
    print(f"Mic list ERROR: {e}")

print("\n=== Live test: say something in 5 seconds ===")
r = sr.Recognizer()
with sr.Microphone() as source:
    print("Adjusting for ambient noise...")
    r.adjust_for_ambient_noise(source, duration=1)
    print("Listening NOW - speak!")
    try:
        audio = r.listen(source, timeout=5, phrase_time_limit=5)
        text = r.recognize_google(audio)
        print(f"\nHeard: '{text}'")
    except sr.WaitTimeoutError:
        print("\nTIMEOUT - no speech detected in 5 seconds")
    except sr.UnknownValueError:
        print("\nSpeech detected but could NOT understand it")
    except Exception as e:
        print(f"\nERROR: {e}")
