import requests, base64, uuid, os, json
from random import randint
from pystyle import Write, Colors
from datetime import datetime
from time import sleep
from colorama import Fore, init
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.console import Console
from rich.console import Console
from rich.prompt import Prompt,IntPrompt
from rich.text import Text
import os
import uuid
import time
import requests
from rich.text import Text
from rich.live import Live
from rich.progress import Progress, SpinnerColumn, BarColumn, TextColumn, TimeElapsedColumn
from pystyle import Write, Colors, Colorate
import threading
def play_music():
    os.system("mpv on_top.mp3 --no-video ")
from rich.console import Console
from rich.text import Text
import random
import time

console = Console()

# Danh sách lời chúc ngẫu nhiên
loi_chuc = [
    "💖 Chúc bạn chạy tool TTC vui vẻ, xu về đầy ví!",
    "🚀 Chạy TTC mạnh mẽ, xu về không nghỉ!",
    "🔥 Dùng tool như thần, nhận xu không ngừng!",
    "💸 Auto chạy – Auto giàu – Auto vui!",
    "🌟 Tool TTC luôn đồng hành cùng bạn làm giàu!",
    "🎯 Đã chơi là có xu, chúc bạn may mắn nhé!",
    "💥 Like tẹt ga – Xu về ào ào – Không lo thiếu!",
    "😎 Ngồi chơi cũng có xu, quá chất luôn!"
]

# Chọn random 1 câu
chuc = random.choice(loi_chuc)

# In hiệu ứng màu ngẫu nhiên
colors = ["bold red", "bold green", "bold blue", "bold cyan", "bold magenta", "bold yellow"]

# Hiệu ứng gõ từng chữ
def type_effect(text, color="bold white", delay=0.03):
    for char in text:
        console.print(Text(char, style=color), end="")
        time.sleep(delay)
    print()

# In lời chúc với hiệu ứng random màu
type_effect(chuc, color=random.choice(colors))
sleep(2)
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

def post_with_retry(url, data, timeout=30):
    session = requests.Session()
    retry = Retry(connect=3, read=3, backoff_factor=1)
    adapter = HTTPAdapter(max_retries=retry)
    session.mount('https://', adapter)
    session.mount('http://', adapter)

    try:
        return session.post(url, data=data, timeout=timeout)
    except requests.exceptions.RequestException as e:
        print(f"❌ Không thể kết nối tới {url}: {e}")
        return None



os.system('cls' if os.name=='nt' else 'clear')
red    = "\033[38;5;196m"  # Đỏ chói
luc    = "\033[1;32m"   # Xanh lá neon
vang   = "\033[38;5;226m"  # Vàng tươi
cam    = "\033[38;5;208m"  # Cam sáng
tim    = "\033[38;5;201m"  # Tím sáng
lam    = "\033[38;5;51m"   # Xanh dương neon
trang  = "\033[38;5;15m"   # Trắng sáng
listck = []
listjob = []
thanh = f'{red}[{trang}</>{red}] {trang}=>'
do = "\033[1;31m"
xanh = "\033[1;36m"

from datetime import datetime
from colorama import Fore

def banner():
    os.system("cls" if os.name == "nt" else "clear")
    print(Colorate.Diagonal(Colors.cyan_to_green, """
    
                      © Bản Quyền Thuộc Phước An-Hưng
                      
     ██╗  ██╗████████╗███████╗    ████████╗ ███████╗ ██████╗  ██████╗ ██╗     
██║  ██║╚══██╔══╝██╔════╝    ╚══██╔══╝ ██╔════╝██╔═══██╗██╔════╝ ██║     
███████║   ██║   █████╗         ██║    █████╗  ██║   ██║██║  ███╗██║     
██╔══██║   ██║   ██╔══╝         ██║    ██╔══╝  ██║   ██║██║   ██║██║     
██║  ██║   ██║   ███████╗       ██║    ███████╗╚██████╔╝╚██████╔╝███████╗
╚═╝  ╚═╝   ╚═╝   ╚══════╝       ╚═╝    ╚══════╝ ╚═════╝  ╚═════╝ ╚══════╝
                        H T S   T O O L
═╝  ╚═╝ ╚═════╝  ╚═════╝  ╚═════╝ 
╠═══════════════════════════════════════════════╣
║▶ Nhóm   :  https://zalo.me/g/mprgxe166        ║
║▶ FaceBook : facebook.com/sintuanhung       ║
║▶ Youtube : youtube.com/@phuocan.9999          ║
║▶ Zalo : 0915.948.201                          ║
╚═══════════════════════════════════════════════╝
════════════════════════════════════════════════════════════
BÁN KEY GIÁ 500Đ/1 NGÀY
════════════════════════════════════════════════════════════


"""))
init(autoreset=True)

def delay_block(seconds):
    seconds = float(seconds)
    with Progress(
        SpinnerColumn(style="bold white"),
        TextColumn("[bold green][Tuấn Hưng] : [bold yellow]{task.fields[remaining]:>4.1f}[/] giây"),
        transient=True,
    ) as progress:
        task = progress.add_task("", total=float(seconds), remaining=float(seconds))
        while seconds > 0:
            sleep(0.1)
            seconds -= 0.1
            progress.update(task, advance=0.1, remaining=seconds)

def countdown(seconds):
    seconds = float(seconds)
    with Progress(
        SpinnerColumn(style="bold white"),
        TextColumn("[bold green][Tuấn Hưng] : [bold yellow]{task.fields[remaining]:>4.1f}[/] giây"),
        transient=True,
    ) as progress:
        task = progress.add_task("", total=float(seconds), remaining=float(seconds))
        while seconds > 0:
            sleep(0.1)
            seconds -= 0.1
            progress.update(task, advance=0.1, remaining=seconds)

  
console = Console()
    
def getjob(cookie, nv):
    headers = {
        "Host":"tuongtaccheo.com",
        "accept":'application/json, text/javascript, *" . "/" . "*; q=0.01',
        "x-requested-with":"XMLHttpRequest",
        "user-agent":"Mozilla/5.0 (Linux; Android 10; Mi 9T Pro) AppleWebKit/537.36 (KHTML, like Gecko) SamsungBrowser/12.1 Chrome/79.0.3945.136 Mobile Safari/537.36",
        "cookie": cookie
    }
    get = requests.get(f'https://tuongtaccheo.com/kiemtien/{nv}/getpost.php',headers=headers)
    return get

def decode_base64(encoded_str):
	decoded_bytes = base64.b64decode(encoded_str)
	decoded_str = decoded_bytes.decode('utf-8')
	return decoded_str

def _encode_to_base64(_data):
	byte_representation = _data.encode('utf-8')
	base64_bytes = base64.b64encode(byte_representation)
	base64_string = base64_bytes.decode('utf-8')
	return base64_string

 # Countdown
 

def chongblock(delaybl):
	for i in range(delaybl, -1, -1):
		Write.Print(f'Đang ở chế độ chống block , sẽ chạy lại sau {i} giây  \r',Colors.rainbow,interval=0.0001);sleep(1); print('                                                        ', end = '\r')

def _Infofb(cookie):
    heads={
        "accept": "*/*",
        "accept-language": "vi-VN,vi;q=0.9,en-US;q=0.8,en;q=0.7", 
        "content-type": "application/x-www-form-urlencoded", 
        "sec-ch-prefers-color-scheme": "light", 
        "sec-ch-ua": "\"Not-A.Brand\";v=\"99\", \"Chromium\";v=\"124\"", 
        "sec-ch-ua-full-version-list": "\"Not-A.Brand\";v=\"99.0.0.0\", \"Chromium\";v=\"124.0.6327.4\"", 
        "sec-ch-ua-mobile": "?0", 
        "sec-ch-ua-model": "\"\"", 
        "sec-ch-ua-platform": "\"Linux\"", 
        "sec-ch-ua-platform-version": "\"\"", 
        "sec-fetch-dest": "empty", 
        "sec-fetch-mode": "cors", 
        "sec-fetch-site": "same-origin", 
        "x-asbd-id": "129477", 
        "x-fb-friendly-name": "ProfileCometTimelineListViewRootQuery", 
        "x-fb-lsd": "7_RkODA0fo-6ShZlbFpHEW"
    }
    get = requests.get("https://www.facebook.com/me", headers=heads, cookies={"cookie": cookie})
    try:
        get = get.url
        get = requests.get(get, headers=heads, cookies={"cookie": cookie}).text
        _sea = get.split(',"NAME":"')[1].split('",')[0]
        _name = bytes(_sea, "utf-8").decode("unicode_escape")
        _fb1 = get.split('["DTSGInitialData",[],{"token":"')[1].split('"')[0]
        _idfb = cookie.split('c_user=')[1].split(';')[0]
        return [_fb1, _idfb, _name]
    except:
        return False
session_id = str(uuid.uuid4())  
def _Like(cookie, uid, type, fb1, idfb):
    headers = {
        "accept": "*/*", 
        "accept-language": "vi-VN,vi;q=0.9,en-US;q=0.8,en;q=0.7", 
        "content-type": "application/x-www-form-urlencoded", 
        "sec-ch-prefers-color-scheme": "light", 
        "sec-ch-ua": "\"Not-A.Brand\";v=\"99\", \"Chromium\";v=\"124\"", 
        "sec-ch-ua-full-version-list": "\"Not-A.Brand\";v=\"99.0.0.0\", \"Chromium\";v=\"124.0.6327.4\"", 
        "sec-ch-ua-mobile": "?0", 
        "sec-ch-ua-model": "\"\"", 
        "sec-ch-ua-platform": "\"Linux\"", 
        "sec-ch-ua-platform-version": "\"\"", 
        "sec-fetch-dest": "empty", 
        "sec-fetch-mode": "cors", 
        "sec-fetch-site": "same-origin", 
        "x-asbd-id": "129477", 
        "x-fb-friendly-name": "CometUFIFeedbackReactMutation", 
        "x-fb-lsd": "7_RkODA0fo-6ShZlbFpHEW"
    }
    _reac = {
        "LIKE": "1635855486666999",
        "LOVE": "1678524932434102",
        "CARE": "613557422527858",
        "HAHA": "115940658764963",
        "WOW": "478547315650144",
        "SAD": "908563459236466",
        "ANGRY": "444813342392137"
    }
    _id_reac = _reac.get(type)
    _data = {
        'av': idfb,
        '__usid': r'6-Tsfgotwhb2nus:Psfgosvgerpwk:0-Asfgotw11gc1if-RV=6:F=',
        '__aaid': '0',
        '__user': idfb,
        '__a': '1',
        '__req': '2c',
        '__hs': '19896.HYP:comet_pkg.2.1..2.1',
        'dpr': '1',
        '__ccg': 'EXCELLENT',
        '__rev': '1014402108',
        '__s': '5vdtpn:wbz2hc:8r67q5',
        '__hsi': '7383159623287270781',
        '__dyn': '7AzHK4HwkEng5K8G6EjBAg5S3G2O5U4e2C17xt3odE98K361twYwJyE24wJwpUe8hwaG1sw9u0LVEtwMw65xO2OU7m221Fwgo9oO0-E4a3a4oaEnxO0Bo7O2l2Utwqo31wiE567Udo5qfK0zEkxe2GewyDwkUe9obrwKxm5oe8464-5pUfEdK261eBx_wHwdG7FoarCwLyES0Io88cA0z8c84q58jyUaUcojxK2B08-269wkopg6C13whEeE4WVU-4EdrxG1fy8bUaU','__csr': 'gug_2A4A8gkqTf2Ih6RFnbk9mBqaBaTs8_tntineDdSyWqiGRYCiPi_SJuLCGcHBaiQXtLpXsyjIymm8oFJswG8CSGGLzAq8AiWZ6VGDgyQiiTBKU-8GczE9USmi4A9DBABHgWEK3K9y9prxaEa9KqQV8qUlxW22u4EnznDxSewLxq3W2K16BxiE5VqwbW1dz8qwCwjoeEvwaKVU6q0yo5a2i58aE7W0CE5O0fdw1jim0dNw7ewPBG0688025ew0bki0cow3c8C05Vo0aNF40BU0rmU3LDwaO06hU06RG6U1g82Bw0Gxw6Gw',
        '__comet_req': '15',
        'fb_dtsg': fb1,
        'jazoest': '25509',
        'lsd': '2JgeTE-rDuLtIVUViHpGjH',
        '__spin_r': '1014402108',
        '__spin_b': 'trunk',
        '__spin_t': '1719025807',
        'fb_api_caller_class': 'RelayModern',
        'fb_api_req_friendly_name': 'CometUFIFeedbackReactMutation',
        'variables': fr'{{"input":{{"attribution_id_v2":"CometHomeRoot.react,comet.home,tap_tabbar,1719027162723,322693,4748854339,,","feedback_id":"{_encode_to_base64("feedback:"+str(uid))}","feedback_reaction_id":"{_id_reac}","feedback_source":"NEWS_FEED","is_tracking_encrypted":true,"tracking":["AZWUDdylhKB7Q-Esd2HQq9i7j4CmKRfjJP03XBxVNfpztKO0WSnXmh5gtIcplhFxZdk33kQBTHSXLNH-zJaEXFlMxQOu_JG98LVXCvCqk1XLyQqGKuL_dCYK7qSwJmt89TDw1KPpL-BPxB9qLIil1D_4Thuoa4XMgovMVLAXncnXCsoQvAnchMg6ksQOIEX3CqRCqIIKd47O7F7PYR1TkMNbeeSccW83SEUmtuyO5Jc_wiY0ZrrPejfiJeLgtk3snxyTd-JXW1nvjBRjfbLySxmh69u-N_cuDwvqp7A1QwK5pgV49vJlHP63g4do1q6D6kQmTWtBY7iA-beU44knFS7aCLNiq1aGN9Hhg0QTIYJ9rXXEeHbUuAPSK419ieoaj4rb_4lA-Wdaz3oWiWwH0EIzGs0Zj3srHRqfR94oe4PbJ6gz5f64k0kQ2QRWReCO5kpQeiAd1f25oP9yiH_MbpTcfxMr-z83luvUWMF6K0-A-NXEuF5AiCLkWDapNyRwpuGMs8FIdUJmPXF9TGe3wslF5sZRVTKAWRdFMVAsUn-lFT8tVAZVvd4UtScTnmxc1YOArpHD-_Lzt7NDdbuPQWQohqkGVlQVLMoJNZnF_oRLL8je6-ra17lJ8inQPICnw7GP-ne_3A03eT4zA6YsxCC3eIhQK-xyodjfm1j0cMvydXhB89fjTcuz0Uoy0oPyfstl7Sm-AUoGugNch3Mz2jQAXo0E_FX4mbkMYX2WUBW2XSNxssYZYaRXC4FUIrQoVhAJbxU6lomRQIPY8aCS0Ge9iUk8nHq4YZzJgmB7VnFRUd8Oe1sSSiIUWpMNVBONuCIT9Wjipt1lxWEs4KjlHk-SRaEZc_eX4mLwS0RcycI8eXg6kzw2WOlPvGDWalTaMryy6QdJLjoqwidHO21JSbAWPqrBzQAEcoSau_UHC6soSO9UgcBQqdAKBfJbdMhBkmxSwVoxJR_puqsTfuCT6Aa_gFixolGrbgxx5h2-XAARx4SbGplK5kWMw27FpMvgpctU248HpEQ7zGJRTJylE84EWcVHMlVm0pGZb8tlrZSQQme6zxPWbzoQv3xY8CsH4UDu1gBhmWe_wL6KwZJxj3wRrlle54cqhzStoGL5JQwMGaxdwITRusdKgmwwEQJxxH63GvPwqL9oRMvIaHyGfKegOVyG2HMyxmiQmtb5EtaFd6n3JjMCBF74Kcn33TJhQ1yjHoltdO_tKqnj0nPVgRGfN-kdJA7G6HZFvz6j82WfKmzi1lgpUcoZ5T8Fwpx-yyBHV0J4sGF0qR4uBYNcTGkFtbD0tZnUxfy_POfmf8E3phVJrS__XIvnlB5c6yvyGGdYvafQkszlRrTAzDu9pH6TZo1K3Jc1a-wfPWZJ3uBJ_cku-YeTj8piEmR-cMeyWTJR7InVB2IFZx2AoyElAFbMuPVZVp64RgC3ugiyC1nY7HycH2T3POGARB6wP4RFXybScGN4OGwM8e3W2p-Za1BTR09lHRlzeukops0DSBUkhr9GrgMZaw7eAsztGlIXZ_4"],"session_id":"{session_id}","actor_id":"{idfb}","client_mutation_id":"3"}},"useDefaultActor":false,"__relay_internal__pv__CometUFIReactionsEnableShortNamerelayprovider":false}}',
        'server_timestamps': 'true',
        'doc_id': '7047198228715224',
    }
    cookies = {
        "cookie": cookie
    }
    _get = requests.post("https://www.facebook.com/api/graphql/",headers=headers, cookies=cookies, params=_data)
    if '{"data":{"feedback_react":{"feedback":{"id":' in _get.text:
        return True
    else:
        return False
    
def _React_Cmt(cookie, idfb, fb1, uid, type):
    _reac = {
        "LIKE": "1635855486666999",
        "LOVE": "1678524932434102",
        "CARE": "613557422527858",
        "HAHA": "115940658764963",
        "WOW": "478547315650144",
        "SAD": "908563459236466",
        "ANGRY": "444813342392137"
    }
    g_now = datetime.now()
    d = g_now.strftime("%Y-%m-%d %H:%M:%S.%f")
    datetime_object = datetime.strptime(d, "%Y-%m-%d %H:%M:%S.%f")
    timestamp = str(datetime_object.timestamp())
    _d  = timestamp.replace('.', '')
    _id_reac = _reac.get(type)
    _headers = {
        "accept": "*/*", 
        "accept-language": "vi-VN,vi;q=0.9,en-US;q=0.8,en;q=0.7", 
        "content-type": "application/x-www-form-urlencoded", 
        "sec-ch-prefers-color-scheme": "light", 
        "sec-ch-ua": "\"Not-A.Brand\";v=\"99\", \"Chromium\";v=\"124\"", 
        "sec-ch-ua-full-version-list": "\"Not-A.Brand\";v=\"99.0.0.0\", \"Chromium\";v=\"124.0.6327.4\"", 
        "sec-ch-ua-mobile": "?0", 
        "sec-ch-ua-model": "\"\"", 
        "sec-ch-ua-platform": "\"Linux\"", 
        "sec-ch-ua-platform-version": "\"\"", 
        "sec-fetch-dest": "empty", 
        "sec-fetch-mode": "cors", 
        "sec-fetch-site": "same-origin", 
        "x-asbd-id": "129477", 
        "x-fb-friendly-name": "CometUFIFeedbackReactMutation", 
        "x-fb-lsd": "5dCcoMgOrU5CgUwl77gn-C"
    }
    _data = {
        'av': idfb, 
        '__aaid': '0', 
        '__user': idfb, 
        '__a': '1', 
        '__req': '1a', 
        '__hs': '19906.HYP:comet_pkg.2.1..2.1', 
        'dpr': '1', 
        '__ccg': 'GOOD', 
        '__rev': '1014619389', 
        '__s': 'z5ciff:vre7af:23swxc', 
        '__hsi': '7387045920424178191', 
        '__dyn': '7AzHK4HwkEng5K8G6EjBAg5S3G2O5U4e2C1vgS3q2ibwyzE2qwJyE24wJwkEkwUx60GE5O0BU2_CxS320om78-221Rwwwqo462mcwfG12wOx62G5Usw9m1YwBgK7o6C2O0B84G1hx-3m1mzXw8W58jwGzEaE5e3ym2SUbElxm3y11xfxmu3W3rwxwjFovUaU3VBwFKq2-azo2NwwwOg2cwMwhEkxebwHwNxe6Uak0zU8oC1hxB0qo4e16wWwjHDzUiwRK6E4-8wLwHw', 
        '__csr': 'gJ0AH5n4n4PhcQW4Oh4JFsIH4f5ji9iWuzqSltFlETn_trnbH_YIJX9iWiAiQBpeht9uYyhrvOOaiSV9CKmriyF4EzjBGh4XRqy8O4Z4HGypAaDAG8DzE-iKii5bUGaiXyocA22iayUOUG9BKUkxe2vBBxe5898S5k48fogxqQU9oO1bwiU9FpEowOBwYwLCw86u2y0Eo885-1uwFwOwpU1jo7-0IU108iw8i0kq0bVw6gBxa4E1g83tw0_yBw2hE012EoG0uG0gh068w23Q0dlw0wKw68Aw0huU0a7VU0jkw0E-w8W0cPK6U', 
        '__comet_req': '15', 
        'fb_dtsg': fb1, 
        'jazoest': '25446', 
        'lsd': '5dCcoMgOrU5CgUwl77gn-C', 
        '__spin_r': '1014619389', 
        '__spin_b': 'trunk', 
        '__spin_t': '1719930656', 
        'fb_api_caller_class': 'RelayModern', 
        'fb_api_req_friendly_name': 'CometUFIFeedbackReactMutation', 
        'variables': '{"input":{"attribution_id_v2":"CometVideoHomeNewPermalinkRoot.react,comet.watch.injection,via_cold_start,1719930662698,975645,2392950137,,","feedback_id":"'+_encode_to_base64("feedback:"+str(uid))+'","feedback_reaction_id":"'+_id_reac+'","feedback_source":"TAHOE","is_tracking_encrypted":true,"tracking":[],"session_id":"'+str(uuid.uuid4())+'","downstream_share_session_id":"'+str(uuid.uuid4())+'","downstream_share_session_origin_uri":"https://fb.watch/t3OatrTuqv/?mibextid=Nif5oz","downstream_share_session_start_time":"'+_d+'","actor_id":"'+idfb+'","client_mutation_id":"1"},"useDefaultActor":false,"__relay_internal__pv__CometUFIReactionsEnableShortNamerelayprovider":false}', 
        'server_timestamps': 'true', 
        'doc_id': '7616998081714004',
    }
    cookies = {
        "cookie": cookie
    }
    _post = requests.post("https://www.facebook.com/api/graphql/",headers=_headers, cookies=cookies, params=_data)
    if '{"data":{"feedback_react":{"feedback":' in _post.text:
        return True
    else:
        return False
    
def _Follow(cookie, idfb, fb1, uid):
    headers = {
        "accept": "*/*", 
        "accept-language": "vi-VN,vi;q=0.9,en-US;q=0.8,en;q=0.7", 
        "content-type": "application/x-www-form-urlencoded", 
        "sec-ch-prefers-color-scheme": "light", 
        "sec-ch-ua": "\"Not-A.Brand\";v=\"99\", \"Chromium\";v=\"124\"", 
        "sec-ch-ua-full-version-list": "\"Not-A.Brand\";v=\"99.0.0.0\", \"Chromium\";v=\"124.0.6327.4\"", 
        "sec-ch-ua-mobile": "?0", "sec-ch-ua-model": "\"\"", 
        "sec-ch-ua-platform": "\"Linux\"", 
        "sec-ch-ua-platform-version": "\"\"", 
        "sec-fetch-dest": "empty", 
        "sec-fetch-mode": "cors", 
        "sec-fetch-site": "same-origin", 
        "x-asbd-id": "129477", 
        "x-fb-friendly-name": "CometUserFollowMutation", 
        "x-fb-lsd": "7_RkODA0fo-6ShZlbFpHEW"
    }
    _data = {
        'av': idfb,
        '__aaid': '0',
        '__user': idfb,
        '__a': '1',
        '__req': '3c',
        '__hs': '19904.HYP:comet_pkg.2.1..2.1',
        'dpr': '1',
        '__ccg': 'GOOD',
        '__rev': '1014584891',
        '__s': 'my2e5i:sn3f24:bhs2dd',
        '__hsi': '7386333891453876768',
        '__dyn': '7AzHK4HwkEng5K8G6EjBAg5S3G2O5U4e2C1vgS3q2ibwNw9G2Saw8i2S1DwUx60GE5O0BU2_CxS320om78c87m221Fwgo9oO0-E4a3a4oaEnxO0Bo7O2l2Utwqo31wiE567Udo5qfK0zEkxe2GewGwkUe9obrwKxm5oe8464-5pUfEe88o4Wm7-2K0-poarCwLyES0Io88cA0z8c84q58jyUaUcojxK2B08-269wkopg6C13whEeE4WVU-4EdrxG1fy8bUaU',
        '__csr': 'g652tR6igD6PnsllELEhOn2WthkQARshlfPvfvlRiNePOWPLRFtv8QmQV94jqQ-VfrnZmih4z9Fp8CjBgxrDL-h5ATQaKiiaBBzqytoxartorHiyAES4oly47FUCu5lDzqwFCBxa4EyiQbjJe8Uy78b8izK26m5USu9yUhwAw-xG9wpFp8G4ojwMwr8jxW10wMwYwgEO1iz85i321ZwKwVwrUuBw4Ey8owt8S12wdq0nC0drw8-3C0VUoyUK3G1Hm0oS01ZBw2Lo034MwEw8l01sZ09a1Bw1hq05SU1c8W01aSw0XMg09CU14o3tw2iob80u5w',
        '__comet_req': '15',
        'fb_dtsg': fb1,
        'jazoest': '25183',
        'lsd': 'HaknqmvLIYQBrJ871R18Fg',
        '__spin_r': '1014584891',
        '__spin_b': 'trunk',
        '__spin_t': '1719764873',
        'fb_api_caller_class': 'RelayModern',
        'fb_api_req_friendly_name': 'CometUserFollowMutation',
        'variables': '{"input":{"attribution_id_v2":"ProfileCometTimelineListViewRoot.react,comet.profile.timeline.list,unexpected,1719765181042,489343,250100865708545,,;SearchCometGlobalSearchDefaultTabRoot.react,comet.search_results.default_tab,unexpected,1719765155735,648442,391724414624676,,;SearchCometGlobalSearchDefaultTabRoot.react,comet.search_results.default_tab,tap_search_bar,1719765153341,865155,391724414624676,,","is_tracking_encrypted":false,"subscribe_location":"PROFILE","subscribee_id":"'+str(uid)+'","tracking":null,"actor_id":"'+str(idfb)+'","client_mutation_id":"5"},"scale":1}',
        'server_timestamps': 'true',
        'doc_id': '25581663504782089',
    }
    cookies = {
        "cookie": cookie
    }
    _Post = requests.post("https://www.facebook.com/api/graphql/", headers=headers, cookies=cookies, params=_data)
    if '"subscribe_status":"IS_SUBSCRIBED"' in _Post.text:
        return True
    else:
        return False
    
def CMT(cookie, id, idfb, fb1, msg:str):
    headers = {
        "accept": "*/*",
        "accept-language": "vi-VN,vi;q=0.9,en-US;q=0.8,en;q=0.7",
        "content-type": "application/x-www-form-urlencoded", 
        "sec-ch-prefers-color-scheme": "light", 
        "sec-ch-ua": "\"Not-A.Brand\";v=\"99\", \"Chromium\";v=\"124\"", 
        "sec-ch-ua-full-version-list": "\"Not-A.Brand\";v=\"99.0.0.0\", \"Chromium\";v=\"124.0.6327.4\"", 
        "sec-ch-ua-mobile": "?0", 
        "sec-ch-ua-model": "\"\"", 
        "sec-ch-ua-platform": "\"Linux\"", 
        "sec-ch-ua-platform-version": "\"\"", 
        "sec-fetch-dest": "empty", 
        "sec-fetch-mode": "cors", 
        "sec-fetch-site": "same-origi
