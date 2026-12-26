"""Many crops in one numbered picture, so signs are read 12 to 16 at a time instead of one by one.
  python3 crop_sheet.py out.jpg a.jpg b.jpg ...      (max 16; 4 across, 640 x 400 each)"""
import cv2, numpy as np, sys, os
W, H, c = 640, 400, []
for i, f in enumerate(sys.argv[2:18], 1):
    m = cv2.imread(f); o = np.zeros((H, W, 3), "u1")
    if m is not None:
        s = min(W / m.shape[1], (H - 26) / m.shape[0]); m = cv2.resize(m, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC if s > 1 else cv2.INTER_AREA); o[26:26 + m.shape[0], :m.shape[1]] = m
    cv2.putText(o, f"{i} {os.path.basename(f)[:-4]}", (4, 20), 0, .7, (90, 255, 90), 2, 16); c.append(o)
while len(c) % 4: c.append(np.zeros((H, W, 3), "u1"))
cv2.imwrite(sys.argv[1], np.vstack([np.hstack(c[i:i + 4]) for i in range(0, len(c), 4)]), [1, 92])
