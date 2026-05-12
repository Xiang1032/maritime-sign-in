import gradio as gr
from datetime import datetime
import os

# --- 強制建立檔案測試 ---
with open("duty_log.txt", "a", encoding="utf-8") as f:
    f.write(f"--- 系統於 {datetime.now()} 啟動 ---\n")
print("!!! 檔案已成功建立，請檢查目錄 !!!")

def maritime_report(name, rank, duty_type):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{now}] 人員:{name} | 職級:{rank} | 類別:{duty_type}\n"
    
    with open("duty_log.txt", "a", encoding="utf-8") as f:
        f.write(log_entry)
        f.flush() # 強制把資料從記憶體推向硬碟
    
    return f"⚓【海事勤務管理系統】\n簽到成功！\n{log_entry}"

app = gr.Interface(
    fn=maritime_report, 
    inputs=[
        gr.Textbox(label="人員姓名"),
        gr.Dropdown(["船長", "輪機長", "大副", "大管輪", "水手"], label="職級"),
        gr.Radio(["航行值勤", "港內值勤", "機艙巡檢"], label="值勤類別")
    ], 
    outputs=gr.Textbox(label="系統回饋"),
    title="🚢 海事勤務簽到系統"
)

app.launch()