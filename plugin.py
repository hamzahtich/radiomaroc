from Plugins.Plugin import PluginDescriptor
from Screens.Screen import Screen
from Components.ActionMap import ActionMap
from Components.Label import Label
from Components.MenuList import MenuList
from enigma import eServiceReference, eTimer
import urllib.request, json, random, os 
VERSION = "2.2"
VERSION_URL = "https://raw.githubusercontent.com/hamzahtich/radiomaroc/main/version.txt"
try:
    with urllib.request.urlopen(VERSION_URL, timeout=5) as r:
        latest = r.read().decode().strip()
    if latest != VERSION:
        raise Exception("UPDATE REQUIRED")
except Exception as e:
    if "UPDATE" in str(e):
        raise
        CODES_URL = "https://raw.githubusercontent.com/hamzahtich/radiomaroc/main/codes.txt/codes.txt"
CODE_FILE = "/usr/lib/enigma2/python/Plugins/Extensions/RadioMaroc/code.txt"
import urllib.request
def getCode():
    try:
        return open(CODE_FILE).read().strip()
    except:
        return ""
def checkCode(code):
    try:
        codes = urllib.request.urlopen(CODES_URL, timeout=5).read().decode()
        return code in codes
    except:
        return False
def saveCode(code):
    from Screens.Screen import Screen
from Components.Label import Label
from Components.ActionMap import ActionMap
from Screens.VirtualKeyBoard import VirtualKeyBoard
class CodeScreen(Screen):
    skin = """<screen position="center,center" size="600,200" title="Radio Maroc - Code"></screen>"""
    def __init__(self, session):
        Screen.__init__(self, session)
        self["text"] = Label("دخل الكود")
        self["key_red"] = Label("خروج")
        self["key_green"] = Label("دخول")
        self["actions"] = ActionMap(["OkCancelActions", "ColorActions"], {"ok": self.askCode, "cancel": self.close, "red": self.close, "green": self.askCode}, -1)
        self.code = getCode()
        if self.code and checkCode(self.code):
            self.close()
    def askCode(self):
        self.session.openWithCallback(self.gotCode, VirtualKeyBoard, title="دخل الكود", text=self.code)
    def gotCode(self, code):
        if not code:
            return
        if checkCode(code):
            saveCode(code)
            self.close()
        else:
            self["text"].setText("CODE INVALID - عاود")
    open(CODE_FILE, "w").write(code)
FLAGS = {"Morocco":"[المغرب]","Algeria":"[الجزائر]","Tunisia":"[تونس]","Saudi Arabia":"[السعودية]","Egypt":"[مصر]","Iraq":"[العراق]","Jordan":"[الأردن]","Lebanon":"[لبنان]","Libya":"[ليبيا]","Mauritania":"[موريتانيا]","Qatar":"[قطر]","Kuwait":"[الكويت]","Oman":"[عمان]","Bahrain":"[البحرين]","UAE":"[الإمارات]"}
COLORS = {"المغرب":"#c1272d","الجزائر":"#006233","تونس":"#e70013","السعودية":"#006c35","مصر":"#ce1126","العراق":"#ce1126","الأردن":"#000000","لبنان":"#ed1c24","ليبيا":"#e70013","موريتانيا":"#006233","قطر":"#8d1b3d","الكويت":"#000000","عمان":"#ef3340","البحرين":"#da291c","الإمارات":"#00732f"}
CACHE = "/usr/lib/enigma2/python/Plugins/Extensions/RadioMaroc/cache.json"
HIST = "/usr/lib/enigma2/python/Plugins/Extensions/RadioMaroc/history.txt"
FAV = "/usr/lib/enigma2/python/Plugins/Extensions/RadioMaroc/fav.txt"
def getCountry(name):
    try:
        if "المغرب" in name: return "المغرب"
        if "الجزائر" in name: return "الجزائر"
        if "تونس" in name: return "تونس"
        if "السعودية" in name: return "السعودية"
        if "مصر" in name: return "مصر"
        if "العراق" in name: return "العراق"
        if "الأردن" in name: return "الأردن"
        if "لبنان" in name: return "لبنان"
        if "ليبيا" in name: return "ليبيا"
        if "موريتانيا" in name: return "موريتانيا"
        if "قطر" in name: return "قطر"
        if "الكويت" in name: return "الكويت"
        if "عمان" in name: return "عمان"
        if "البحرين" in name: return "البحرين"
        if "الإمارات" in name: return "الإمارات"
    except:
        pass
    return "المغرب"
class PlayerScreen(Screen):
    def __init__(self, session, stations, index):
        Screen.__init__(self, session)
        self.skin = chr(60) + 'screen name="PlayerScreen" position="center,center" size="1280,720" title="Radio Maroc" backgroundColor="#000000"' + chr(62) + chr(60) + 'widget name="beacon" position="540,20" size="200,80" font="Regular;50" halign="center" foregroundColor="#ffffff" backgroundColor="#c1272d" /' + chr(62) + chr(60) + 'widget name="title" position="20,120" size="1240,80" font="Regular;60" halign="center" foregroundColor="#ffcc00" backgroundColor="transparent" /' + chr(62) + chr(60) + 'widget name="info" position="20,220" size="1240,60" font="Regular;40" halign="center" foregroundColor="#ffffff" backgroundColor="transparent" /' + chr(62) + chr(60) + 'widget name="flag" position="20,300" size="1240,60" font="Regular;40" halign="center" foregroundColor="#00ff00" backgroundColor="transparent" /' + chr(62) + chr(60) + 'widget name="eq" position="20,380" size="1240,80" font="Regular;70" halign="center" foregroundColor="#00bfff" backgroundColor="transparent" /' + chr(62) + chr(60) + 'widget name="btn_ok" position="20,600" size="250,50" font="Regular;35" halign="center" foregroundColor="#ffffff" backgroundColor="#1a7f1a" /' + chr(62) + chr(60) + 'widget name="btn_exit" position="290,600" size="250,50" font="Regular;35" halign="center" foregroundColor="#ffffff" backgroundColor="#7f1a1a" /' + chr(62) + chr(60) + 'widget name="btn_nav" position="560,600" size="700,50" font="Regular;35" halign="center" foregroundColor="#ffffff" backgroundColor="#1a1a7f" /' + chr(62) + chr(60) + 'widget name="credit" position="20,680" size="1240,30" font="Regular;25" halign="center" foregroundColor="#888888" backgroundColor="transparent" /' + chr(62) + chr(60) + '/screen' + chr(62)
        self.stations = stations
        self.index = index
        self.sleepMin = 0
        self.sleepTimer = eTimer()
        self.sleepTimer.callback.append(self.sleepStop)
        self["beacon"] = Label("المغرب")
        self["title"] = Label("")
        self["info"] = Label("مباشر - كتسمع دابا")
        self["flag"] = Label("راديو المغرب")
        self["eq"] = Label("")
        self["btn_ok"] = Label("موافق - رجوع")
        self["btn_exit"] = Label("خروج - خروج")
        self["btn_nav"] = Label("فوق / تحت - تبدل | أصفر: مفضلة | أزرق: نعاس | أخضر: معلومات")
        self["credit"] = Label("Conçu par Hamza Htich")
        self["actions"] = ActionMap(["OkCancelActions", "DirectionActions", "ColorActions"], {"ok": self.close, "cancel": self.close, "up": self.next, "down": self.prev, "left": self.prev, "right": self.next, "yellow": self.toggleFav, "blue": self.sleepCycle, "green": self.showInfo})
        self.timer = eTimer()
        self.timer.callback.append(self.updateEq)
        self.timer.start(200)
        self.play()
    def updateEq(self):
        bars = ["▂","▃","▄","▅","▆","▇","█"]
        eq = ""
        for i in range(20):
            eq += random.choice(bars) + " "
        self["eq"].setText(eq)
    def play(self):
        st = self.stations[self.index]
        name = st[0]
        url = st[1]
        bit = st[2] if len(st) > 2 else ""
        self["title"].setText(name)
        info = "مباشر - القناة " + str(len(self.stations)) + " من " + str(self.index+1)
        if bit:
            info += " - " + str(bit) + " kbps"
        self["info"].setText(info)
        self["flag"].setText("المحطة: " + name)
        c = getCountry(name)
        self["beacon"].setText(c)
        try:
            self["beacon"].instance.setBackgroundColor(int(COLORS.get(c, "#c1272d")[1:], 16))
        except:
            pass
        try:
            with open(HIST, "a") as f:
                f.write(name + "\n")
        except:
            pass
        try:
            ref = eServiceReference(4097, 0, url)
            self.session.nav.playService(ref)
        except:
            pass
    def next(self):
        self.index = (self.index + 1) % len(self.stations)
        self.play()
    def prev(self):
        self.index = (self.index - 1) % len(self.stations)
        self.play()
    def toggleFav(self):
        name = self.stations[self.index][0]
        try:
            favs = open(FAV).read().splitlines() if os.path.exists(FAV) else []
            if name in favs:
                favs.remove(name)
                self["info"].setText("تمت إزالة من المفضلة: " + name)
            else:
                favs.append(name)
                self["info"].setText("تمت الإضافة للمفضلة: " + name)
            open(FAV,"w").write("\n".join(favs))
        except:
            pass
    def sleepCycle(self):
        if self.sleepMin == 0:
            self.sleepMin = 30
            self["info"].setText("نعاس بعد 30 دقيقة")
        elif self.sleepMin == 30:
            self.sleepMin = 60
            self["info"].setText("نعاس بعد 60 دقيقة")
        elif self.sleepMin == 60:
            self.sleepMin = 120
            self["info"].setText("نعاس بعد 120 دقيقة")
        else:
            self.sleepMin = 0
            self["info"].setText("تم إلغاء النعاس")
        if self.sleepMin > 0:
            self.sleepTimer.start(self.sleepMin * 60 * 1000)
        else:
            self.sleepTimer.stop()
    def sleepStop(self):
        try:
            self.session.nav.stopService()
        except:
            pass
        self.close()
    def showInfo(self):
        st = self.stations[self.index]
        name = st[0]
        url = st[1]
        bit = st[2] if len(st) > 2 else "غير معروف"
        self["info"].setText("البلد: " + getCountry(name) + " | الجودة: " + str(bit) + " | " + url[:40])
class RadioMaroc(Screen):
    def __init__(self, session):
        Screen.__init__(self, session)
        self.skin = chr(60) + 'screen name="RadioMaroc" position="center,center" size="1280,720" title="Radio Maroc" backgroundColor="#000000"' + chr(62) + chr(60) + 'widget name="beacon" position="1080,10" size="180,60" font="Regular;40" halign="center" foregroundColor="#ffffff" backgroundColor="#c1272d" /' + chr(62) + chr(60) + 'widget name="title" position="10,10" size="1000,60" font="Regular;45" halign="center" foregroundColor="#ffcc00" backgroundColor="transparent" /' + chr(62) + chr(60) + 'widget name="list" position="10,100" size="1260,460" scrollbarMode="showOnDemand" selectionBackgroundColor="#00bfff" selectionForegroundColor="#000000" font="Regular;35" itemHeight="60" /' + chr(62) + chr(60) + 'widget name="info" position="10,570" size="1260,50" font="Regular;35" foregroundColor="#ffffff" backgroundColor="transparent" /' + chr(62) + chr(60) + 'widget name="btn_ok" position="10,630" size="250,50" font="Regular;35" halign="center" foregroundColor="#ffffff" backgroundColor="#1a7f1a" /' + chr(62) + chr(60) + 'widget name="btn_exit" position="280,630" size="250,50" font="Regular;35" halign="center" foregroundColor="#ffffff" backgroundColor="#7f1a1a" /' + chr(62) + chr(60) + 'widget name="btn_nav" position="550,630" size="720,50" font="Regular;35" halign="center" foregroundColor="#ffffff" backgroundColor="#1a1a7f" /' + chr(62) + chr(60) + 'widget name="credit" position="10,690" size="1260,30" font="Regular;25" halign="center" foregroundColor="#888888" backgroundColor="transparent" /' + chr(62) + chr(60) + '/screen' + chr(62)
        self.stations = []
        self.allStations = []
        self["beacon"] = Label("المغرب")
        self["title"] = Label("راديو المغرب - كل القنوات العربية")
        self["list"] = MenuList([])
        self["info"] = Label("كنجيب كل القنوات...")
        self["btn_ok"] = Label("موافق - تشغيل")
        self["btn_exit"] = Label("خروج - خروج")
        self["btn_nav"] = Label("فوق / تحت - تنقل | أزرق: بحث | أصفر: مفضلة | أحمر: الأخيرة")
        self["credit"] = Label("Conçu par Hamza Htich")
        self["actions"] = ActionMap(["OkCancelActions", "DirectionActions", "ColorActions"], {"ok": self.play, "cancel": self.close, "up": self["list"].up, "down": self["list"].down, "blue": self.search, "yellow": self.toggleFav, "red": self.showHistory})
        self.load()
    def load(self):
        try:
            if os.path.exists(CACHE):
                try:
                    data = open(CACHE).read()
                    arr = json.loads(data)
                    self.stations = [(x[0], x[1], x[2] if len(x)>2 else "") for x in arr]
                    self.allStations = list(self.stations)
                    self["list"].setList([x[0] + " - " + str(i+1) for i, x in enumerate(self.stations)])
                    self["info"].setText("لقينا " + str(len(self.stations)) + " قناة! اختار و دير موافق")
                    return
                except:
                    pass
            countries = ["Morocco","Algeria","Tunisia","Saudi Arabia","Egypt","Iraq","Jordan","Lebanon","Libya","Mauritania","Qatar","Kuwait","Oman","Bahrain","UAE"]
            for c in countries:
                try:
                    limit = 300 if c == "Morocco" else 100
                    url = "https://de1.api.radio-browser.info/json/stations/bycountry/" + c.replace(" ","%20") + "?limit=" + str(limit) + "&hidebroken=true"
                    req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0 Enigma2"})
                    data = urllib.request.urlopen(req, timeout=5).read().decode("utf-8")
                    arr = json.loads(data)
                    flag = FLAGS.get(c, "")
                    for s in arr:
                        name = flag + " " + s.get("name","Unknown")
                        u = s.get("url_resolved") or s.get("url")
                        b = s.get("bitrate", "")
                        if u:
                            self.stations.append((name,u,b))
                except:
                    pass
            extra = [("[المغرب] راديو أمازيغ","https://snrtlive.ice.infomaniak.ch/amazigh-128.mp3","128"),("[المغرب] راديو أزوان","https://azawan.ice.infomaniak.ch/azawan-128.mp3","128"),("[المغرب] راديو أتبير","https://atbir.ice.infomaniak.ch/atbir-128.mp3","128"),("[الجزائر] القناة الأولى","http://stream.radioalgerie.dz/chaine1.mp3","128"),("[الجزائر] القناة الثانية","http://stream.radioalgerie.dz/chaine2.mp3","128"),("[الجزائر] القناة الثالثة","http://stream.radioalgerie.dz/chaine3.mp3","128"),("[الجزائر] Jil FM","http://stream.radioalgerie.dz/jilfm.mp3","128"),("[الجزائر] Radio Coran","http://stream.radioalgerie.dz/coran.mp3","128"),("[الجزائر] Radio Culture","http://stream.radioalgerie.dz/culture.mp3","128"),("[الجزائر] Radio Algerie Internationale","http://stream.radioalgerie.dz/internationale.mp3","128"),("[الجزائر] Radio Oran","http://stream.radioalgerie.dz/oran.mp3","128"),("[الجزائر] Radio Constantine","http://stream.radioalgerie.dz/constantine.mp3","128"),("[الجزائر] Radio Annaba","http://stream.radioalgerie.dz/annaba.mp3","128"),("[الجزائر] Radio Setif","http://stream.radioalgerie.dz/setif.mp3","128"),("[الجزائر] Radio Tizi Ouzou","http://stream.radioalgerie.dz/tiziouzou.mp3","128"),("[الجزائر] Radio Bejaia","http://stream.radioalgerie.dz/bejaia.mp3","128"),("[تونس] Mosaique FM","https://mosaiquefm.ice.infomaniak.ch/mosaiquefm-high.mp3","128"),("[تونس] Radio IFM","https://ifm.ice.infomaniak.ch/ifm-high.mp3","128"),("[تونس] Radio Zitouna","https://zitouna.ice.infomaniak.ch/zitouna-high.mp3","128"),("[تونس] Radio Shems FM","https://shemsfm.ice.infomaniak.ch/shemsfm-high.mp3","128")]
            for n,u,b in extra:
                if n not in [x[0] for x in self.stations]:
                    self.stations.append((n,u,b))
            self.allStations = list(self.stations)
            try:
                open(CACHE,"w").write(json.dumps(self.stations))
            except:
                pass
            self["list"].setList([x[0] + " - " + str(i+1) for i, x in enumerate(self.stations)])
            self["info"].setText("لقينا " + str(len(self.stations)) + " قناة! اختار و دير موافق")
        except Exception as e:
            self["info"].setText("مشكل: " + str(e))
    def play(self):
        if not self.stations:
            return
        idx = self["list"].getCurrentIndex()
        self.session.open(PlayerScreen, self.stations, idx)
    def search(self):
        from Screens.VirtualKeyBoard import VirtualKeyBoard
        self.session.openWithCallback(self.doSearch, VirtualKeyBoard, title="بحث عن قناة", text="")
    def doSearch(self, text):
        if text:
            filtered = [s for s in self.allStations if text.lower() in s[0].lower()]
            self["list"].setList([s[0] + " - " + str(i+1) for i, s in enumerate(filtered)])
            self.stations = filtered
    def toggleFav(self):
        idx = self["list"].getCurrentIndex()
        if idx < 0 or idx >= len(self.stations):
            return
        name = self.stations[idx][0]
        try:
            favs = open(FAV).read().splitlines() if os.path.exists(FAV) else []
            if name in favs:
                favs.remove(name)
                self["info"].setText("تمت إزالة من المفضلة: " + name)
            else:
                favs.append(name)
                self["info"].setText("تمت الإضافة للمفضلة: " + name)
            open(FAV,"w").write("\n".join(favs))
        except:
            pass
    def showHistory(self):
        try:
            if not os.path.exists(HIST):
                self["info"].setText("ماكاين حتى قناة في الأخيرة")
                return
            hist = open(HIST).read().splitlines()
            hist = list(reversed(hist))[:20]
            filtered = [s for s in self.allStations if s[0] in hist]
            if not filtered:
                self["info"].setText("ماكاين حتى قناة في الأخيرة")
                return
            self["list"].setList([s[0] + " - " + str(i+1) for i, s in enumerate(filtered)])
            self.stations = filtered
            self["info"].setText("الأخيرة: " + str(len(filtered)) + " قناة")
        except Exception as e:
            self["info"].setText("مشكل: " + str(e))
def openRadio(session, **kwargs):
    session.open(RadioMaroc)
def main(session, **kwargs):
    code = getCode()
    if code and checkCode(code):
        session.open(RadioMaroc)
    else:
        session.openWithCallback(lambda ret: session.open(RadioMaroc) if getCode() and checkCode(getCode()) else None, CodeScreen)
def Plugins(**kwargs):
    return [PluginDescriptor(name="Radio Maroc", description="Radio Maroc", where=PluginDescriptor.WHERE_PLUGINMENU, fnc=main)]
