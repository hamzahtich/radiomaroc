from Plugins.Plugin import PluginDescriptor
from Screens.Screen import Screen
from Components.ActionMap import ActionMap
from Components.Label import Label
from Components.MenuList import MenuList
from enigma import eServiceReference, eTimer
import urllib.request, json, random, os

# === HAMZA PROTECTION V2.0 - Radio Maroc - Original By Hamza Htich ===
# الى حيدتي هاد الكود - البلوجين غادي يحبس
HAMZA_ORIGINAL = "Hamza Htich"
HAMZA_VERSION = "2.0"
HAMZA_SERVER = "https://raw.githubusercontent.com/hamzahtich/radiomaroc/main/version.txt"

def hamza_check():
    try:
        me = open(__file__).read()
        if "Hamza Htich" not in me:
            return False
        bad = ["ElsatPanel", "elsat", "Elsat Panel"]
        for b in bad:
            if b.lower() in me.lower():
                return False
        try:
            req = urllib.request.Request(HAMZA_SERVER, headers={"User-Agent":"Mozilla/5.0"})
            v = urllib.request.urlopen(req, timeout=3).read().decode("utf-8").strip()
            if v and v != HAMZA_VERSION:
                return "UPDATE"
        except:
            pass
        return True
    except:
        return True

HAMZA_STATUS = hamza_check()
# === END PROTECTION ===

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
        self["info