import re
import sys
import time
from translate import translate
# from deep_translator import GoogleTranslator

def translate_srt(input_path: str, output_path: str):
    print(f"📂 读取文件: {input_path}")
    with open(input_path, "r", encoding="utf-8") as f:
        raw = f.read()

    # 按标准 SRT 块分割
    blocks = re.split(r'\n\s*\n', raw.strip())
    translated_blocks = []
    # translator = GoogleTranslator(source='ja', target='zh-CN')

    print(f"🔍 共检测到 {len(blocks)} 条字幕，开始翻译...\n")
    for idx, block in enumerate(blocks, 1):
        lines = block.split('\n')
        if len(lines) < 3:
            translated_blocks.append(block)
            continue

        seq, timecode = lines[0], lines[1]
        raw_text = '\n'.join(lines[2:])

        if raw_text.strip():
            # 逐行翻译以保留原始换行结构
            trans_lines = []
            for line in raw_text.split('\n'):
                if line.strip():
                    if line.startswith("[refused]"):
                      line = line.replace("[refused]", "")
                      print("deep translate:" + line)
                      try:
                          trans_result = translate(line, True)
                          trans_lines.append(trans_result.content)
                      except Exception as e:
                          trans_lines.append(line)  # 异常则保留原文
                    else:
                      trans_lines.append(line)  # 异常则保留原文
                    # 避免 Google 免费接口限流
                    # time.sleep(0.05)
                else:
                    trans_lines.append(line)
            translated_text = '\n'.join(trans_lines)
        else:
            translated_text = raw_text

        translated_blocks.append(f"{seq}\n{timecode}\n{translated_text}")
        if idx % 20 == 0:
            print(f"✅ 已处理 {idx}/{len(blocks)}")

    # 写入结果
    with open(output_path, "w", encoding="utf-8") as f:
        f.write('\n\n'.join(translated_blocks) + '\n')
    print(f"\n🎉 翻译完成！已保存至: {output_path}")

if __name__ == "__main__":
    INPUT_FILE = "/home/knightingal/demo.wav.zh.srt"
    OUTPUT_FILE = "/home/knightingal/demo.wav.zh.final.srt"
    
    if __import__('os').path.exists(INPUT_FILE):
        translate_srt(INPUT_FILE, OUTPUT_FILE)
    else:
        print(f"⚠️ 输入文件不存在: {INPUT_FILE}")
        sys.exit(1)
