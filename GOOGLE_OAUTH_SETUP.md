# إعداد تسجيل الدخول عبر Google

## الخطوات:

### 1. إنشاء مشروع Google Cloud

1. اذهب إلى [Google Cloud Console](https://console.cloud.google.com/)
2. أنشئ مشروع جديد أو اختر مشروع موجود
3. اذهب إلى "APIs & Services" > "Credentials"

### 2. إنشاء OAuth 2.0 Client ID

1. اضغط على "Create Credentials" > "OAuth client ID"
2. اختر "Web application"
3. أضف Authorized JavaScript origins:
   - `http://localhost:5173`
   - `http://localhost:3000`
   - (أضف رابط موقعك عند النشر)
4. أضف Authorized redirect URIs:
   - `http://localhost:5173`
   - `http://localhost:3000`
5. احفظ Client ID

### 3. إضافة Client ID إلى المشروع

1. أنشئ ملف `.env` في مجلد `frontend/`
2. أضف:
   ```
   VITE_GOOGLE_CLIENT_ID=your-client-id-here
   ```

### 4. تفعيل Google Sign-In API

1. في Google Cloud Console
2. اذهب إلى "APIs & Services" > "Library"
3. ابحث عن "Google Sign-In API"
4. اضغط "Enable"

### 5. إعادة تشغيل الخادم

```bash
cd frontend
npm run dev
```

الآن يمكن للمستخدمين تسجيل الدخول عبر Google!
