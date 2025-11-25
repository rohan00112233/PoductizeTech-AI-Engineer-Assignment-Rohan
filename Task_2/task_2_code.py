import os
import cv2
import numpy as np
import argparse

def load_pairs(input_dir):
    files = os.listdir(input_dir)
    before = sorted([f for f in files if f.endswith(".jpg") and "~2" not in f])
    after = sorted([f for f in files if f.endswith(".jpg") and "~2" in f])

    pairs = []
    for b in before:
        base = b.replace(".jpg", "")
        a = base + "~2.jpg"
        if a in after:
            pairs.append((b, a))

    return pairs

def detect_changes(before_img, after_img):
    diff = cv2.absdiff(before_img, after_img)
    gray = cv2.cvtColor(diff, cv2.COLOR_BGR2GRAY)
    _, thresh = cv2.threshold(gray, 25, 255, cv2.THRESH_BINARY)
    dilated = cv2.dilate(thresh, None, iterations=3)
    contours, _ = cv2.findContours(dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    return contours

def process(input_dir, output_dir):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    pairs = load_pairs(input_dir)

    for before_name, after_name in pairs:
        before_path = os.path.join(input_dir, before_name)
        after_path = os.path.join(input_dir, after_name)

        before = cv2.imread(before_path)
        after = cv2.imread(after_path)

        if before is None or after is None:
            continue

        contours = detect_changes(before, after)

        for c in contours:
            x, y, w, h = cv2.boundingRect(c)
            if w * h < 300:
                continue
            cv2.rectangle(after, (x, y), (x + w, y + h), (0, 0, 255), 3)

        out_name = before_name.replace(".jpg", "-3.jpg")
        out_path = os.path.join(output_dir, out_name)
        cv2.imwrite(out_path, after)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input_dir", type=str, required=True)
    parser.add_argument("--output_dir", type=str, required=True)
    args = parser.parse_args()
    process(args.input_dir, args.output_dir)
