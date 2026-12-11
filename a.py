import os, re, subprocess, b
d = os.path.dirname([p for p in os.walk(".") for f in p[2] if f.startswith("settings.gradle")][0])
os.chdir(d)
subprocess.run('find . -name "*.xml" -type f -exec sed -i -E \'s/(android|app):(cardElevation|cornerRadius|cardCornerRadius|cardBackgroundColor|strokeWidth)="[^"]*"//g\' {} +', shell=True)
m = open("app/src/main/AndroidManifest.xml").read()
p = '<uses-permission android:name="android.permission.INTERNET"/>\n<uses-permission android:name="android.permission.ACCESS_FINE_LOCATION"/>\n'
m = re.sub(r'android:(icon|roundIcon)="[^"]*"', '', m).replace("<application", p + '<application android:usesCleartextTraffic="true" ')
open("app/src/main/AndroidManifest.xml", "w").write(m.replace("android:label=", 'android:icon="@drawable/ic_maydan" android:roundIcon="@drawable/ic_maydan" android:label='))
open("app/src/main/res/drawable/ic_maydan.xml", "w").write('<vector xmlns:android="http://android.com" android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108"><path android:fillColor="#0B3B24" android:pathData="M0,0h108v108h-108z"/><path android:fillColor="#D4AF37" android:pathData="M54,18C38.5,18 26,30.5 26,46c0,21 28,46 28,46s28,-25 28,-46C82,30.5 69.5,18 54,18z"/></vector>')
open("app/src/main/res/drawable/bg_sharkia.xml", "w").write('<vector xmlns:android="http://android.com" android:width="300dp" android:height="300dp" android:viewportWidth="300" android:viewportHeight="300"><path android:fillColor="#180B3B24" android:strokeColor="#400B3B24" android:strokeWidth="3" android:pathData="M145,25 L195,35 L235,65 L255,115 L240,165 L210,210 L175,255 L130,275 L95,250 L75,205 L55,160 L65,110 L95,65 Z"/></vector>')
open("app/src/main/java/com/sharkia/maydan/MainActivity.kt", "w").write(b.KT)
subprocess.run("gradle assembleDebug", shell=True, check=True)
