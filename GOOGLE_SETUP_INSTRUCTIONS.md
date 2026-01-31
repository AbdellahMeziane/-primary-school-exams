# دليل إعداد تسجيل الدخول عبر Google - خطوة بخطوة

## لماذا تحتاج Google OAuth؟

تسجيل الدخول عبر Google يجعل الأمر أسهل للمستخدمين - لا حاجة لكلمات مرور معقدة!

## الخطوات التفصيلية:

### 1. إنشاء حساب Google Cloud (مجاني)

1. اذهب إلى: https://console.cloud.google.com/
2. سجل دخول بحساب Google الخاص بك
3. اضغط على "Create Project" أو "إنشاء مشروع"
4. أدخل اسم المشروع (مثلاً: "مدرستي")
5. اضغط "Create"

### 2. تفعيل Google Sign-In API

1. من القائمة الجانبية، اختر "APIs & Services" > "Library"
2. ابحث عن "Google Sign-In API" أو "Identity Platform"
3. اضغط "Enable" أو "تفعيل"

### 3. إنشاء OAuth 2.0 Client ID

1. اذهب إلى "APIs & Services" > "Credentials"
2. اضغط "Create Credentials" > "OAuth client ID"
3. إذا طُلب منك، اضغط "Configure Consent Screen":
   - اختر "External" (للتطبيقات الخارجية)
   - أدخل اسم التطبيق: "مدرستي"
   - أدخل بريدك الإلكتروني
   - احفظ وأكمل
4. في صفحة "Create OAuth client ID":
   - Application type: اختر "Web application"
   - Name: "مدرستي Web Client"
   - Authorized JavaScript origins: أضف:
     ```
     http://localhost:5173
     http://localhost:3000
     ```
   - Authorized redirect URIs: أضف:
     ```
     http://localhost:5173
     http://localhost:3000
     ```
5. اضغط "Create"
6. **انسخ Client ID** (سيظهر في نافذة منبثقة)

### 4. إضافة Client ID إلى المشروع

1. في مجلد `frontend/`، أنشئ ملف جديد اسمه `.env`
2. أضف السطر التالي (استبدل YOUR_CLIENT_ID بالرقم الذي نسخته):
   ```
   VITE_GOOGLE_CLIENT_ID=YOUR_CLIENT_ID_HERE
   ```
3. مثال:
   ```
   VITE_GOOGLE_CLIENT_ID=123456789-abcdefghijklmnop.apps.googleusercontent.com
   ```

### 5. إعادة تشغيل الخادم

1. أوقف الخادم (اضغط Ctrl+C)
2. أعد تشغيله:
   ```bash
   cd frontend
   npm run dev
   ```

### 6. التحقق من العمل

1. افتح الموقع: http://localhost:5173
2. اذهب إلى "كيف أنشئ حسابي؟"
3. يجب أن ترى زر Google Sign-In يعمل!

## ملاحظات مهمة:

- ⚠️ **لا تشارك Client ID** مع أحد - إنه خاص بمشروعك
- 🔒 في الإنتاج، أضف رابط موقعك الحقيقي في Authorized origins
- 📝 يمكنك إنشاء أكثر من Client ID لمشاريع مختلفة
- 🆓 Google OAuth مجاني حتى 100 مستخدم يومياً

## مشاكل شائعة وحلولها:

### المشكلة: "Google Client ID not configured"
**الحل**: تأكد من وجود ملف `.env` في مجلد `frontend/` وأنه يحتوي على `VITE_GOOGLE_CLIENT_ID`

### المشكلة: "Redirect URI mismatch"
**الحل**: تأكد من إضافة `http://localhost:5173` في Authorized redirect URIs في Google Cloud Console

### المشكلة: الزر لا يظهر
**الحل**: 
1. تأكد من إعادة تشغيل الخادم بعد إضافة `.env`
2. افتح Console في المتصفح (F12) وتحقق من الأخطاء
3. تأكد من أن Client ID صحيح

## للمساعدة:

إذا واجهت مشكلة، أرسل:
1. رسالة الخطأ من Console (F12)
2. تأكد من أن ملف `.env` موجود وصحيح
3. تأكد من تفعيل Google Sign-In API
