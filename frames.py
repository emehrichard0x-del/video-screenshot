import cv2
import os

# ===== CONFIG =====
VIDEO_DIR = ""      # folder with your videos
OUTPUT_DIR = ""
IMAGE_FORMAT = "jpg"
# ==================

os.makedirs(OUTPUT_DIR, exist_ok=True)


for video_file in os.listdir(VIDEO_DIR):
    each_dir=(os.path.splitext(video_file)[0])
    try:
        os.mkdir(OUTPUT_DIR+"/"+each_dir)
    except OSError as e:
        pass
    

for (root,dirs,files) in os.walk(OUTPUT_DIR, topdown=True):
    
    #extension = os.path.splitext()[0]
    for d in dirs:
        
        #print(root+"/"+d)
         

        video_extensions = (".mp4", ".avi", ".mkv", ".mov", ".flv", ".wmv")

        for video_file in os.listdir(VIDEO_DIR):
            if not video_file.lower().endswith(video_extensions):
                continue

            
            video_path = os.path.join(VIDEO_DIR, video_file)
            video_name = os.path.splitext(video_file)[0]
            if(d==video_name):
                 
                #print(video_name)

                cap = cv2.VideoCapture(video_path)

                if not cap.isOpened():
                    print(f"[!] Cannot open {video_file}")
                    continue

                total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
                for i in range(3,total_frames):
                    middle_frame = total_frames // i  # pick middle frame
                    print(middle_frame)

                    cap.set(cv2.CAP_PROP_POS_FRAMES, middle_frame)
                    success, frame = cap.read()

                if success:
                    output_path = os.path.join(
                        root+"/"+d, f"{video_name}_{middle_frame}.{IMAGE_FORMAT}"
                    )
                    cv2.imwrite(output_path, frame)
                    print(f"[✓] Saved frame for {video_file}")
                else:
                    print(f"[!] Failed to read frame from {video_file}")

                cap.release()

    print("1 screenshot")
