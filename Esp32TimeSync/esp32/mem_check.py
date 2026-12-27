# 画面に何も出ないとき、原因を探す試験。 プログラムを、1つずつ読み込んで、どこで失敗するか、メモリが何バイト余っているかを出す。
# 実行(Windows): py -m mpremote connect COM5 run mem_check.py
import gc
gc.collect()
print("空きメモリ(最初) =", gc.mem_free(), "バイト")
for name in ("lcd", "huskylens2", "hl_status", "drive"):
    try:
        __import__(name)
        gc.collect()
        print("OK ", name, " 読み込み後の空き =", gc.mem_free())
    except Exception as e:
        print("NG ", name, "->", type(e).__name__, e)
print("done")
