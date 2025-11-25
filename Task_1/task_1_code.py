import os
import sys
import argparse
import importlib

try:
    cv2 = importlib.import_module("cv2")
except ImportError:
    print("[ERROR] The 'cv2' module (OpenCV) is not installed.")
    sys.exit(1)

def pair_images(input_dir):
    files = sorted(os.listdir(input_dir))
    thermal = [f for f in files if "_AT" in f]
    visible = [f for f in files if "_Z" in f]
    pairs = []
    for t in thermal:
        base = t.replace("_AT", "")
        for v in visible:
            if v.replace("_Z", "") == base:
                pairs.append((t, v))
    return pairs

def create_output(input_dir, output_dir):
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    pairs = pair_images(input_dir)
    if len(pairs) == 0:
        print("[ERROR] No image pairs found.")
        return
    for thermal_file, visible_file in pairs:
        t_img = cv2.imread(os.path.join(input_dir, thermal_file))
        v_img = cv2.imread(os.path.join(input_dir, visible_file))
        if t_img is None or v_img is None:
            continue
        v_img = cv2.resize(v_img, (t_img.shape[1], t_img.shape[0]))
        combined = cv2.hconcat([t_img, v_img])
        out_name = thermal_file.replace("_AT", "_OUTPUT")
        cv2.imwrite(os.path.join(output_dir, out_name), combined)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--input_dir", required=True)
    parser.add_argument("--output_dir", required=True)
    args = parser.parse_args()
    create_output(args.input_dir, args.output_dir)
