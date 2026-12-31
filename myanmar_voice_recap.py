import asyncio
import os
import edge_tts

# မြန်မာအသံ ရွေးချယ်မှုများ
# အမျိုးသမီးအသံ: "my-MM-NilarNeural"
# အမျိုးသားအသံ: "my-MM-ThihaNeural"
VOICE_NAME = "my-MM-ThihaNeural"

# အသံနှုန်းထားနှင့် အသံအနိမ့်အမြင့် ချိန်ညှိခြင်း (ဥပမာ: "+10%", "-5%")
RATE = "+0%"
PITCH = "+0Hz"

async def generate_recap_voice(text: str, output_file: str = "myanmar_recap.mp3", voice: str = VOICE_NAME):
    """မြန်မာစာသားကို အသံဖိုင် (MP3) အဖြစ် ပြောင်းလဲပေးသည့် Function"""
    if not text.strip():
        raise ValueError("Recap စာသား အလွတ်ဖြစ်နေပါသည်။")
    
    communicate = edge_tts.Communicate(text=text, voice=voice, rate=RATE, pitch=PITCH)
    await communicate.save(output_file)
    print(f"အသံဖိုင်ကို အောင်မြင်စွာ ဖန်တီးပြီးပါပြီ: {os.path.abspath(output_file)}")

def main():
    # ဤနေရာတွင် မိမိ Recap လုပ်လိုသော ဇာတ်လမ်း သို့မဟုတ် စာသားကို ထည့်ပါ
    recap_script = """
    မင်္ဂလာပါ။ ဒီနေ့မှာတော့ လူကြိုက်များတဲ့ ဇာတ်လမ်းတိုလေးတစ်ပုဒ်ကို မြန်မာလို အတိုချုံး ပြန်လည်တင်ဆက်ပေးသွားပါမယ်။
    ဇာတ်လမ်းအစမှာတော့ မင်းသားက အခက်အခဲပေါင်းစုံကို ရင်ဆိုင်ပြီး သူ့ရဲ့ ရည်မှန်းချက်ကို အကောင်အထည်ဖော်ဖို့ ကြိုးစားနေတာကို တွေ့ရပါတယ်။
    အဆုံးသတ်မှာတော့ သူ့ရဲ့ ဇွဲလုံ့လကြောင့် အောင်မြင်မှုရရှိသွားခဲ့ပါတယ်။
    """
    
    output_filename = "myanmar_recap.mp3"
    asyncio.run(generate_recap_voice(recap_script, output_filename))

if __name__ == "__main__":
    main()
