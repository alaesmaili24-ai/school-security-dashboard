import cv2
import winsound  # sound (Windows only)

cap = cv2.VideoCapture(0)

ret, frame1 = cap.read()
ret, frame2 = cap.read()

while True:
    diff = cv2.absdiff(frame1, frame2)
    gray = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    _, thresh = cv2.threshold(blur, 20, 255, cv2.THRESH_BINARY)

    # detect motion intensity
    motion_level = thresh.sum()

    if motion_level > 500000:  # threshold (tweak it)
        print("🔴 ALERT! Movement detected!")

        # sound alarm
        winsound.Beep(1000, 500)

        cv2.putText(frame1, "ALERT!", (50, 50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1, (0, 0, 255), 3)
    else:
        print("🟢 Safe")

    cv2.imshow("Security Camera", frame1)

    frame1 = frame2
    ret, frame2 = cap.read()

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
