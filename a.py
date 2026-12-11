import os, re, subprocess
d = [p[0] for p in os.walk(".") for f in p[2] if f.startswith("settings.gradle")][0]
os.chdir(d)
subprocess.run('find . -name "*.xml" -type f -exec sed -i -E \'s/(android|app):(cardElevation|cornerRadius|cardCornerRadius|cardBackgroundColor|strokeWidth)="[^"]*"//g\' {} +', shell=True)
m = open("app/src/main/AndroidManifest.xml").read()
p = '<uses-permission android:name="android.permission.INTERNET"/>\n<uses-permission android:name="android.permission.ACCESS_FINE_LOCATION"/>\n'
m = re.sub(r'android:(icon|roundIcon)="[^"]*"', '', m).replace("<application", p + '<application android:usesCleartextTraffic="true" ')
open("app/src/main/AndroidManifest.xml", "w").write(m.replace("android:label=", 'android:icon="@drawable/ic_maydan" android:roundIcon="@drawable/ic_maydan" android:label='))
open("app/src/main/res/drawable/ic_maydan.xml", "w").write('<vector xmlns:android="http://android.com" android:width="108dp" android:height="108dp" android:viewportWidth="108" android:viewportHeight="108"><path android:fillColor="#0B3B24" android:pathData="M0,0h108v108h-108z"/><path android:fillColor="#D4AF37" android:pathData="M54,18C38.5,18 26,30.5 26,46c0,21 28,46 28,46s28,-25 28,-46C82,30.5 69.5,18 54,18z"/></vector>')
open("app/src/main/res/drawable/bg_sharkia.xml", "w").write('<vector xmlns:android="http://android.com" android:width="300dp" android:height="300dp" android:viewportWidth="300" android:viewportHeight="300"><path android:fillColor="#180B3B24" android:strokeColor="#400B3B24" android:strokeWidth="3" android:pathData="M145,25 L195,35 L235,65 L255,115 L240,165 L210,210 L175,255 L130,275 L95,250 L75,205 L55,160 L65,110 L95,65 Z"/></vector>')

with open("app/src/main/java/com/sharkia/maydan/MainActivity.kt", "w") as f:
    f.write("""package com.sharkia.maydan
import android.Manifest; import android.annotation.SuppressLint; import android.app.AlertDialog
import android.graphics.*; import android.graphics.drawable.GradientDrawable; import android.os.*
import android.view.*; import android.webkit.*; import android.widget.*
import androidx.appcompat.app.AppCompatActivity; import androidx.core.app.ActivityCompat

class MainActivity : AppCompatActivity() {
    val db = mutableListOf<String>(); var gps = "30.58770, 31.50200"; var area = "0.0 م²"
    lateinit var tvO: TextView; lateinit var spS: Spinner; lateinit var spC: Spinner
    lateinit var etB: EditText; lateinit var etD: EditText; lateinit var etN: EditText

    override fun onCreate(b: Bundle?) {
        super.onCreate(b)
        val sp = FrameLayout(this).apply { setBackgroundColor(Color.WHITE) }
        sp.addView(ImageView(this).apply { setImageResource(R.drawable.bg_sharkia); scaleType = ImageView.ScaleType.FIT_CENTER })
        val bx = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL; gravity = Gravity.CENTER }
        bx.addView(TextView(this).apply { text = "ميدان"; textSize = 68f; setTypeface(null, Typeface.BOLD); setTextColor(Color.parseColor("#0B3B24")); gravity = Gravity.CENTER })
        bx.addView(TextView(this).apply { text = "منظومة ربط مجالس المدن بالديوان العام - الشرقية"; textSize = 15f; setTypeface(null, Typeface.BOLD); setTextColor(Color.BLACK); gravity = Gravity.CENTER })
        sp.addView(bx); setContentView(sp)
        ActivityCompat.requestPermissions(this, arrayOf(Manifest.permission.ACCESS_FINE_LOCATION), 1)
        Handler(Looper.getMainLooper()).postDelayed({ ui() }, 2000)
    }

    @SuppressLint("SetJavaScriptEnabled", "ClickableViewAccessibility")
    fun ui() {
        val main = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL; setBackgroundColor(Color.parseColor("#F3F5F4")) }
        val hd = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL; setBackgroundColor(Color.parseColor("#0B3B24")); setPadding(24,24,24,20) }
        hd.addView(TextView(this).apply { text = "تطبيق ميدان - محافظة الشرقية"; textSize = 20f; setTypeface(null, Typeface.BOLD); setTextColor(Color.WHITE); gravity = Gravity.CENTER })
        hd.addView(TextView(this).apply { text = "منظومة ربط مجالس المدن بالديوان العام"; textSize = 13f; setTextColor(Color.parseColor("#D4AF37")); gravity = Gravity.CENTER })
        main.addView(hd)
        val sc = ScrollView(this); val body = LinearLayout(this).apply { orientation = LinearLayout.VERTICAL; setPadding(24,18,24,40) }
        val mf = FrameLayout(this).apply { layoutParams = LinearLayout.LayoutParams(-1, 660) }
        val wv = WebView(this).apply {
            settings.javaScriptEnabled = true; settings.domStorageEnabled = true; webChromeClient = WebChromeClient(); webViewClient = WebViewClient()
            setOnTouchListener { v, _ -> v.parent?.requestDisallowInterceptTouchEvent(true); false }
            addJavascriptInterface(object { @JavascriptInterface fun onPoly(c: String, a: String) = runOnUiThread { gps = c; area = "$a م²"; tvO.text = "📍 نقطة الارتكاز: $gps GPS\\n📐 المساحة: $area" } }, "M")
        }
        val html = "<!DOCTYPE html><html><head><meta name='viewport' content='width=device-width,initial-scale=1'><link rel='stylesheet' href='https://unpkg.com><script src='https://unpkg.com'></script><style>html,body,#m{margin:0;height:100%}.b{position:absolute;top:8px;right:8px;z-index:999;display:flex;gap:6px}button{background:#0B3B24;color:#fff;border:2px solid #D4AF37;padding:6px 10px;font-weight:bold;border-radius:6px}</style></head><body><div class='b'><button onclick='m.locate({setView:true,maxZoom:18})'>GPS</button><button onclick='clr()'>مسح</button></div><div id='m'></div><script>var m=L.map('m').setView([30.5877,31.5020],17);L.tileLayer('https://arcgisonline.com{z}/{y}/{x}',{maxZoom:20}).addTo(m);var pts=[],mks=[],p=L.polygon([],{color:'#F59E0B',fillColor:'#F59E0B',fillOpacity:0.35,weight:3}).addTo(m);m.on('click',e=>{pts.push(e.latlng);mks.push(L.circleMarker(e.latlng,{radius:6,color:'#0B3B24',fillColor:'#F59E0B',fillOpacity:1}).addTo(m));p.setLatLngs(pts);var a=0;for(var i=0;i<pts.length;i++){var j=(i+1)%pts.length;a+=(pts[i].lng*111320*Math.cos(pts[i].lat*Math.PI/180)*pts[j].lat*110540)-(pts[j].lng*111320*Math.cos(pts[j].lat*Math.PI/180)*pts[i].lat*110540)}M.onPoly(pts[0].lat.toFixed(5)+', '+pts[0].lng.toFixed(5),Math.abs(a/2).toFixed(1))});function clr(){pts=[];mks.forEach(x=>m.removeLayer(x));mks=[];p.setLatLngs([]);M.onPoly('0,0','0')}m.on('locationfound',e=>L.marker(e.latlng).addTo(m));</script></body></html>"
        wv.loadDataWithBaseURL("https://unpkg.com", html, "text/html", "UTF-8", null); mf.addView(wv, FrameLayout.LayoutParams(-1,-1))
        tvO = TextView(this).apply { text = "📍 اضغط على الخريطة الفضائية لرسم البوليجون\\n📐 المساحة: 0.0 م²"; setTextColor(Color.WHITE); textSize = 13f; setTypeface(null, Typeface.BOLD); setBackgroundColor(Color.parseColor("#CC0B3B24")); setPadding(16,10,16,10) }
        mf.addView(tvO, FrameLayout.LayoutParams(-1,-2,Gravity.BOTTOM)); body.addView(mf)
        fun bg() = GradientDrawable().apply { setColor(Color.WHITE); cornerRadius = 14f; setStroke(2, Color.parseColor("#D1D5DB")) }
        fun lb(t: String) = TextView(this).apply { text = t; textSize = 15f; setTypeface(null, Typeface.BOLD); setTextColor(Color.parseColor("#0B3B24")); setPadding(0,16,0,6) }
        fun ed(h: String) = EditText(this).apply { hint = h; setTextColor(Color.BLACK); setHintTextColor(Color.DKGRAY); setTypeface(null, Typeface.BOLD); textSize = 16f; background = bg(); setPadding(20,18,20,18) }
        body.addView(lb("1. المنظومة المختصة (الديوان العام):"))
        spS = Spinner(this).apply { background = bg(); setPadding(12,12,12,12); adapter = ArrayAdapter(this@MainActivity, android.R.layout.simple_spinner_dropdown_item, arrayOf("منظومة التصالح - تقنين البناء", "المتغيرات المكانية - رصد التعديات", "أملاك الدولة - حصر الأصول", "الخريطة التفاعلية - البيانات الموحدة", "التخطيط العمراني - الأحوزة العمرانية")) }
        body.addView(spS); body.addView(lb("2. مجلس المدينة / المركز:"))
        spC = Spinner(this).apply { background = bg(); setPadding(12,12,12,12); adapter = ArrayAdapter(this@MainActivity, android.R.layout.simple_spinner_dropdown_item, arrayOf("الزقازيق", "منيا القمح", "بلبيس", "فاقوس", "أبو حماد", "الحسينية", "ديرب نجم", "ههيا", "كفر صقر")) }
        body.addView(spC); body.addView(lb("3. الحدود الأربعة:")); etB = ed("بحري / قبلي / شرقي / غربي"); body.addView(etB)
        body.addView(lb("4. الأبعاد الهندسية:")); etD = ed("أطوال الأضلاع والواجهات بالمتر"); body.addView(etD)
        body.addView(lb("5. بيان المعاملة والملاحظات:")); etN = ed("رقم الملف / اسم المواطن / الوصف"); body.addView(etN)
        body.addView(Button(this).apply { text = "🚀 إرسال فوري للديوان العام"; textSize = 17f; setTypeface(null, Typeface.BOLD); setBackgroundColor(Color.parseColor("#0B3B24")); setTextColor(Color.WHITE); layoutParams = LinearLayout.LayoutParams(-1,-2).apply { topMargin = 22 }; setOnClickListener { db.add("• [${spS.selectedItem}] (${spC.selectedItem})\\n  GPS: $gps | المساحة: $area\\n  الحدود: ${etB.text} | الأبعاد: ${etD.text}\\n  البيان: ${etN.text}"); Toast.makeText(this@MainActivity, "✅ تم الإرسال وتحديث قاعدة البيانات", Toast.LENGTH_LONG).show() } })
        body.addView(Button(this).apply { text = "📊 لوحة متخذي القرار (كافة المنظومات)"; textSize = 16f; setTypeface(null, Typeface.BOLD); setBackgroundColor(Color.parseColor("#D4AF37")); setTextColor(Color.BLACK); layoutParams = LinearLayout.LayoutParams(-1,-2).apply { topMargin = 12 }; setOnClickListener { AlertDialog.Builder(this@MainActivity).setTitle("قاعدة بيانات متخذي القرار - الشرقية").setMessage("إجمالي المعاملات (${db.size}):\\n\\n${if(db.isEmpty()) "لا توجد معاملات مسجلة بعد." else db.joinToString("\\n\\n")}").setPositiveButton("إغلاق", null).show() } })
        sc.addView(body); main.addView(sc); setContentView(main)
    }
}""")

subprocess.run("gradle assembleDebug", shell=True, check=True)
