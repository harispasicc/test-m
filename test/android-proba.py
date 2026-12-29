"""Otvara aplikaciju na virtuelnom Androidu, odigra jednu rundu i snima ekrane."""
import re, subprocess, time, os
PKG = 'com.muljator.igra'
os.makedirs('slike', exist_ok=True)

def adb(*a, out=False):
    return subprocess.run(['adb', *a], check=True, capture_output=out).stdout if out else subprocess.run(['adb', *a], check=True)

def shot(name):
    open(f'slike/{name}.png', 'wb').write(adb('exec-out', 'screencap', '-p', out=True))

def find(text, tries=20):
    for _ in range(tries):
        subprocess.run(['adb', 'shell', 'uiautomator', 'dump', '/sdcard/u.xml'], capture_output=True)
        xml = subprocess.run(['adb', 'shell', 'cat', '/sdcard/u.xml'], capture_output=True, text=True).stdout
        for node in re.findall(r'<node [^>]*>', xml):
            if re.search(r'(text|content-desc)="[^"]*' + re.escape(text), node):
                x1, y1, x2, y2 = map(int, re.search(r'bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"', node).groups())
                if x2 > x1 and y2 > y1:
                    return (x1 + x2) // 2, (y1 + y2) // 2
        time.sleep(2)
    shot('greska')
    raise SystemExit(f'Nema na ekranu: {text}')

def tap(text):
    x, y = find(text)
    adb('shell', 'input', 'tap', str(x), str(y))
    time.sleep(1)

adb('shell', 'svc', 'wifi', 'disable'); adb('shell', 'svc', 'data', 'disable')
adb('shell', 'am', 'start', '-W', '-n', f'{PKG}/.MainActivity')
find('Play'); shot('1-pocetna')
tap('Play'); find('Deal the words'); shot('2-igraci')
tap('Deal the words')
for i in range(4):
    tap('I have it')
    x, y = find('Press and hold')
    p = subprocess.Popen(['adb', 'shell', 'input', 'swipe', str(x), str(y), str(x), str(y), '3000'])
    time.sleep(1.5)
    if i == 0: shot('3-rijec')
    p.wait(); tap('Got it')
find('First to speak'); shot('4-prica')
tap('Vote'); tap('Player 1'); shot('5-glasanje'); tap('Reveal the truth'); time.sleep(1)
shot('6-dalje')
xml = adb('exec-out', 'uiautomator', 'dump', '/dev/tty', out=True).decode()
if 'Guessed it' in xml: tap('Got it wrong')
find('New round'); shot('7-rezultat')
adb('shell', 'input', 'swipe', '500', '1500', '500', '300', '300'); time.sleep(1)
tap('End the night'); find('Share'); time.sleep(2); shot('8-kraj')
tap('Share'); time.sleep(4); shot('9-podijeli')
log = adb('logcat', '-d', out=True).decode(errors='ignore')
bad = [l for l in log.splitlines() if 'FATAL EXCEPTION' in l or ('chromium' in l and 'Uncaught' in l)]
print('\n'.join(bad) or 'Nema rušenja ni grešaka.')
raise SystemExit(1 if bad else 0)
