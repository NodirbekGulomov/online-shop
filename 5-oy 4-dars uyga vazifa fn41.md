1-topshiriq

Siz online shop uchun database model yaratishingiz kerak.  
 Bu sistemada:

* bitta product bir nechta categoryga tegishli bo‘lishi mumkin  
* bitta category ichida ko‘p product bo‘lishi mumkin

SQLAlchemy yordamida many-to-many relationship yarating.

Talablar:

1. `Product` model yarating  
   * id  
   * nomi  
   * narxi  
   * miqdori  
2. `Category` model yarating  
   * id  
   * nomi  
   * description  
3. Product va Category orasida many-to-many relationship yarating  
4. Quyidagi ma’lumotlarni databasega qo‘shing:  
   * kamida 5 ta product  
   * kamida 4 ta category  
   * har bir product kamida 2 ta categoryga tegishli bo‘lsin  
5. Query yozing:  
   * barcha productlarni categorylari bilan chiqarish  
   * barcha categorylarni productlari bilan chiqarish  
   * ma’lum category ichidagi productlarni chiqarish  
   * ma’lum productning barcha categorylarini chiqarish

2-topshiriq

Pythonda dict data typeni noldan toliq tushuntiradigan video yoki maqola yozing. Siz tayyorlagan materialni oqigan odam pythonda dict mavzusini mustaqil o’rgana olishi kerak. Sifatli ish qiling\!

