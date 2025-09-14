import os
import cv2
import time
import glob
from emailing import send_email
from threading import Thread

video = cv2.VideoCapture(0)

# video.set(cv2.CAP_PROP_FRAME_WIDTH, 1920)
# video.set(cv2.CAP_PROP_FRAME_HEIGHT, 1080)

time.sleep(1)

first_frame = None
status_list = []
count_m = 1

def clean_folder():
    print('Cleaning folder')
    images = glob.glob('images/*.png')
    for image in images:
        os.remove(image)
    print('Done')


while True:
    status = 0
    check, frame = video.read()

    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    gray_frame_gau = cv2.GaussianBlur(gray_frame, (21, 21), 0)


    if first_frame is None:
        first_frame = gray_frame_gau

    delta_frame = cv2.absdiff(first_frame, gray_frame_gau)


    thresh = cv2.threshold(delta_frame, 60, 255, cv2.THRESH_BINARY)[1]
    dil = cv2.dilate(thresh, None, iterations=2)
    cv2.imshow('Video', dil)

    contours, check = cv2.findContours(dil, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    for contour in contours:
        if cv2.contourArea(contour) < 5000:
            continue
        x, y, w, h = cv2.boundingRect(contour)
        rect = cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 3)
        if rect.any():
            status = 1
            cv2.imwrite(f'images/{count_m}.png', frame)
            count_m += 1
            all_images = glob.glob('images/*.png')
            index = int(len(all_images) / 2)
            image_with_object = all_images[index]




    status_list.append(status)
    status_list = status_list[-2:]

    if status_list[0] == 1 and status_list[1] == 0:
        email_thread = Thread(target=send_email, args=(image_with_object, ))
        email_thread.daemon = True


        email_thread.daemon = True

        email_thread.start()



    cv2.imshow('Video', frame)

    key = cv2.waitKey(1)
    if key == ord('q'):
        break


video.release()

clean_thread = Thread(target=clean_folder)
clean_thread.start()



