<p align="center">✦ &nbsp; HUZI9951 &nbsp; ✦</p>

# Class attendance with YOLOv8

A Flask page for marking who is in the current lecture. A webcam frame goes through a YOLOv8 face model, the crop is matched against saved encodings, and the name is logged against the subject on the timetable.

This was a semester project. The encodings and sample attendance files in the repo are from that class.

## Pieces

| File | Role |
| --- | --- |
| `app.py` | Flask routes: landing page, timetable, capture, start recognition, download a month |
| `facerec.py` | Webcam loop, YOLOv8 detect, match, write attendance |
| `encoding.py` | Build `encodings.npy` from known faces |
| `takephoto.py` | Capture a still |
| `timetable.csv` | Day, time slot, subject |
| `yolov8n-face-lindevs.pt` | Face weights |

`encrypt.py` can encrypt image files in an `images/` folder. It does not run on import. The key file is local only.

## Run

```bash
pip install flask pandas opencv-python face_recognition numpy ultralytics cryptography
```

Put known face images through `encoding.py` so `encodings.npy` and `classNames.csv` match the people you want to mark. Generate a key only if you use `encrypt.py`:

```bash
python -c "from cryptography.fernet import Fernet; open('secret.key','wb').write(Fernet.generate_key())"
```

`secret.key` is gitignored. Do not commit it.

```bash
python app.py
```

Paths in `facerec.py` and `app.py` point at files in this folder, not at a machine-specific desktop path.
