B = 60 / 128; BAR = 4 * B
# (klip, ss, bar, kabur_muka, modnet_latar)
SEGS = [("c9031", 3.4, 1, False, False), ("c9011", 3.0, 2, False, False), ("c9009", 0.0, 2, True, True), ("c9010", 15.8, 2, True, True),
        ("c9008", 3.0, 2, True, False), ("c9014", 0.0, 1, True, True), ("c9010", 20.5, 2, True, True), ("c9014", 18.0, 1, True, True),
        ("c9009", 5.0, 2, True, True), ("c9010", 25.9, 2, True, True), ("c9029", 0.6, 2, False, False)]
VF = "fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,eq=contrast=1.06:saturation=1.28:brightness=0.04:gamma=1.06,colorbalance=rs=0.03:rm=0.03:bm=-0.02"
IDS = [0, 1, 3, 4, 5, 6, 7, 8, 9, 10, 2]  # id kandungan (teks/KEEP) ikut kedudukan
