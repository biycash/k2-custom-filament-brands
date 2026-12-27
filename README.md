# K2 Custom Filament Brands

Creality K2 yazıcının dokunmatik ekranına **kendi filament markalarınızı** ekleyin.
Porima, Rhinolab, SAVA, Filamix… ne kullanıyorsanız, ekranda kendi adı ve markasıyla görünsün ve CFS yuvasına atanabilsin.

🇬🇧 [English version](README.en.md)

> **Gayriresmî bir araçtır, Creality ile bağlantısı yoktur.** Yazıcının içindeki bir sistem dosyasını değiştirir.
> Aşağıdaki [riskleri](#önce-okuyun-riskler-ve-sınırlamalar) okuyun. Tüm sorumluluk kullanıcıya aittir.

---

## Ne işe yarar?

| | Normalde | Bu araçla |
|---|---|---|
| Ekrandaki markalar | Sadece **Creality** ve **Generic** | Creality, Generic **ve sizin markalarınız** |
| Creality Print'te eklediğiniz özel filamentler | Ekranda **görünmez** | **Kendi markası ve adıyla** görünür |
| Örnek | Generic → ABS → Generic ABS | **Porima** → ABS → **Porima ABS Basic** |

Bir kez çalıştırırsınız. Creality Print'te özel filament ekledikçe veya firmware güncellemesinden sonra tekrar çalıştırırsınız.
Creality yeni resmi malzeme listesi gönderdiğinde markalar silinir; isterseniz **[otomatik onarım](#otomatik-onarım-isteğe-bağlı)**
bunları yazıcıda kendiliğinden geri ekler.

> **Yenilik (1.1.0):** Otomatik onarım ve [kullanırken yaşadıklarımız](#kullanırken-yaşadıklarımız). Markalarınız birkaç
> günde bir kayboluyorsa sebebi ve çözümü orada.

## Neden ekranda görünmüyorlar?

Yazıcı, Creality hesabınızdaki bütün kişisel filament profillerini zaten indiriyor. Ama ekrana yalnızca
bir **sistem profilinden türetilmiş** olanları ekliyor. Creality Print'teki **"Özel filament ekle"** ile oluşturulan
profillerin "üst profili" (`inherits`) boş olduğu için yazıcı bunları sessizce atlıyor.

"Farklı kaydet" ile Generic bir profilden türetirseniz profil ekrana gelir, ama markası hep **Generic** görünür.
Bu araç, yazıcının kendi malzeme listesine sizin markanızla gerçek kayıtlar ekler.

---

## Önce okuyun: riskler ve sınırlamalar

- **Root erişimi gerekir.** Yazıcıda root (SSH) girişini açmanız gerekiyor. Bazı kaynaklar bunun garantiyi
  etkileyebileceğini söylüyor; yazıcı da açarken bir risk uyarısı gösteriyor.
- **Bir sistem dosyası değiştirilir.** Araç yazıcının malzeme listesini düzenler. Bir hata olursa ekrandaki malzeme
  seçimi bozulabilir. Bu yüzden araç her değişiklikten önce hem yazıcıda hem bilgisayarda **yedek alır**, önce
  **deneme** yapar ve tek tıkla **geri alma** sunar.
- **Firmware güncellemesi kayıtları büyük ihtimalle siler.** Güncellemeden sonra aracı yeniden çalıştırın.
- **Creality resmi malzeme listesini güncellediğinde markalar silinir.** Bu 1-5 günde bir oluyor (bkz.
  [yaşadıklarımız](#kullanırken-yaşadıklarımız)). Aracı yeniden çalıştırın ya da otomatik onarımı açın.
- **Otomatik onarım (isteğe bağlı) yazıcıya bir zamanlanmış görev (cron) ekler.** Bu da bir sistem değişikliğidir.
  Paketteki sürüm gerçek yazıcıda henüz çalıştırılmadı (aynı yöntemin kişisel sürümü bir K2 Pro'da kullanılıyor). Kapatmak tek tıktır ve araç kaldırılınca kendiliğinden kapanır.
- **Ekrandaki kayıt yalnızca yuvayı tanımlar.** Baskı sıcaklığı, hız ve diğer ayarlar Creality Print'teki profilinizden
  G-code ile gelir. Ancak filament yükleme ve boşaltma sırasında yazıcı ekrandaki kaydın sıcaklık aralığını kullanabilir;
  her yeni filamentin ilk kullanımında bunu izleyin.
- **Creality Print yuvayı profilinizle otomatik eşleştirmeyebilir.** Baskıyı gönderirken yuva ile profili elle seçin.
- **Otomatik yedekleme (auto refill):** Aynı tür ve aynı renkteki yuvalar "aynı malzeme" sayılır. Farklı markalarınız
  varsa yuvalara **farklı renkler** verin, yoksa biri bitince yazıcı diğerine geçebilir.
- **HIPS gibi yazıcının tanımadığı türler** ekranda kendi türüyle görünür. K2 Pro'da sorunsuz çalıştı; sizde sorun
  çıkarsa [Sorun giderme](#sorun-giderme-sss) bölümüne bakın.
- **Yalnızca K2 Pro'da test edildi.** K2 Plus, K2 ve K2 SE için test edilmedi. Bu modellerde önce deneme modunu
  çalıştırın (`-DryRun`, aşağıda). Sonucu bir [Issue](../../issues) açarak paylaşırsanız diğerlerine de yol gösterir.
- **Baskı sırasında çalıştırmayın.** Araç yazıcı baskıdaysa zaten durur.
- **Ekran nozül boyuna göre süzmüyor.** Her filament ailesi ekranda **tek kayıt** olarak görünür ve 0.2/0.4/0.6/0.8
  profillerini birlikte kapsar.
- **Creality Print'te çok sayıda profili kısa sürede oluşturmayın.** Bu aracın konusu değil, ama Creality bulutu toplu
  işlemlerde hesabı geçici olarak kısıtlayabiliyor (`1088 Please do not repeat the same operation`).

---

## Gereksinimler

- **Yazıcı:** Creality K2 Pro (test edildi). K2 Plus / K2 / K2 SE (test edilmedi).
- **Bilgisayar:** Windows 10 veya 11 (betikle kurulum için). Mac / Linux için: [Elle kurulum](docs/manual-install.md).
- **Creality Print 7.x**, filamentleriniz **"Özel filament ekle"** ile eklenmiş olmalı. Profilde **Marka (Vendor)** ve
  **Tür** doğru seçili olsun. Creality Print profil adını kendisi `Porima ABS Basic @Creality K2 Pro 0.4 nozzle` biçiminde verir.
- Yazıcı ve bilgisayar **aynı ağda** olmalı.
- İlk çalıştırmada internet gerekir (SSH için gereken PowerShell modülü otomatik indirilir).

---

## Kurulum (betikle, önerilen)

### 1. Yazıcıda root erişimini açın

1. Yazıcının ekranında **Ayarlar**'a girin ve aşağı kaydırıp **Root account information**'a dokunun.
2. Risk uyarısını okuyun, **"I have read and understood the risks of Root login"** kutusunu işaretleyin.
3. **30 saniye** bekleyin, sonra **OK**'e basın.
4. Ekranda görünen **root parolasını** bir yere not edin.

Fabrika ayarlarına dönerseniz bu adımı tekrarlamanız gerekir.
(Kaynaklar: [SimplyPrint K2 Pro kılavuzu](https://simplyprint.io/setup-guide/creality/k2-pro/on-printer),
[Helper Script Wiki – SSH](https://sw3defy.github.io/Creality-Helper-Script-Wiki-K2-Plus/firmwares/ssh-connection/))

### 2. Yazıcının IP adresini öğrenin

Ekranda **Ayarlar → Ağ**. Örnek: `192.168.1.25`.

### 3. Filamentlerinizi Creality Print'te hazırlayın

- Her filament için Creality Print'te **"Özel filament ekle"** ile profil oluşturun. **Marka** ve **Tür** alanlarını doldurun.
- Hangi nozüller için profil açtıysanız (0.2/0.4/0.6/0.8) hepsi tek ekran kaydında toplanır. Ayarlar 0.4 profilinden
  alınır; 0.4 yoksa 0.6, 0.8, 0.2 sırasıyla.
- Generic bir profilden **"Farklı kaydet"** ile oluşturduğunuz profiller zaten ekrana geliyor (marka Generic olarak); araç onlara dokunmaz.

### 4. Aracı indirin

1. Bu sayfanın üstündeki yeşil **Code** düğmesine, sonra **Download ZIP**'e tıklayın.
2. ZIP dosyasına sağ tıklayıp **Tümünü ayıkla** deyin. ZIP'in içinden çalıştırmayın, önce klasöre çıkarın.

### 5. Çalıştırın

Çıkardığınız klasörde **`Install-K2CustomFilamentBrands.cmd`** dosyasına çift tıklayın.

- Windows **"Windows bilgisayarınızı korudu"** derse: **Ek bilgi → Yine de çalıştır**.
- **Posh-SSH yüklensin mi?** sorusuna ilk seferde `E` yazın.
- **IP adresi** ve **root parolası** istenir. Parola yazarken ekranda görünmez, bu normal. Parola hiçbir yere kaydedilmez.
- Creality Print'te birden fazla yazıcı için özel profiliniz varsa hangisinin bu yazıcı olduğu sorulur.
- Araç eklenecek kayıtları listeler ve **önce yazıcıda dener**; bu aşamada hiçbir şey değişmez.
- **"Yukarıdaki kayıtlar yazıcıya yazılsın mı?"** sorusuna `E` yazın.

Örnek çıktı (kısaltılmış):

```text
[2] Creality Print profilleriniz okunuyor
   Creality Print: 7.0 | account folder: 1234567890 | printer: Creality K2 Pro | families: 21
   90001 | Porima ABS Basic         | Porima   | ABS  | nozzles 0.2,0.4,0.6,0.8
   90019 | SAVA TPU 60A             | SAVA     | TPU  | nozzles 0.2,0.4,0.6,0.8
[3] Yazicida deneniyor (canli dosyalar degismez)
   RESULT entries=77 count=77 custom=21 skipped=0 brands=Creality,Generic,Porima,SAVA,...
Yukaridaki kayitlar yaziciya yazilsin mi? (E/H, Y/N): E
[5] Kontrol
Yazicinin listesi: 77 malzeme, bu aracin kayitlari: 21
Tamam. Markalar ekranda hemen gorunmeli; gorunmezse yaziciyi yeniden baslatin.
```

### 6. Ekranda kontrol edin

Bir CFS yuvasında filament seçimini açın. Marka listesinde kendi markalarınız ve altlarında filamentleriniz görünmeli.
Görünmezse yazıcıyı yeniden başlatın.

**Önce sadece denemek isterseniz** (hiçbir şey yazmaz): klasörde adres çubuğuna `cmd` yazıp Enter'a basın, açılan pencerede:

```bat
Install-K2CustomFilamentBrands.cmd -DryRun
```

---

## Ne zaman tekrar çalıştırmalıyım?

- **Firmware güncellemesinden sonra** (markalar kaybolursa). Otomatik onarımı kullanıyorsanız onu da yeniden açın.
- **Creality yeni resmi malzeme listesi gönderdiğinde** (markalar birkaç günde bir kayboluyorsa). Otomatik onarım açıksa
  gerek yoktur.
- Creality Print'te **yeni özel filament eklediğinizde** veya mevcut birinin değerlerini değiştirdiğinizde.

Tekrar çalıştırmak güvenlidir: araç önce kendi eklediği kayıtları kaldırır, sonra güncel listeyi ekler. Kimlikler
(`90001`, `90002`…) sabit kalır. Creality Print'te profil kaydetmek eklenen kayıtları silmez (test edildi).

## Otomatik onarım (isteğe bağlı)

Creality yeni bir resmi malzeme listesi yayınladığında yazıcı onu indirir ve listenin tamamının üzerine yazar.
Bu araçla eklenen markalar da o sırada silinir. **Otomatik onarım** açıkken yazıcı bunu kendisi düzeltir.

- **Açmak:** Önce `Install-K2CustomFilamentBrands.cmd` ile markaları kurun. Sonra **`Enable-K2AutoRepair.cmd`**
  dosyasına çift tıklayın (IP ve root parolası istenir, onay sorulur).
- **Kapatmak:** **`Disable-K2AutoRepair.cmd`**. `Uninstall-K2CustomFilamentBrands.cmd` de otomatik onarımı kapatır.

Nasıl çalışır:

- Yazıcıya 10 dakikada bir çalışan küçük bir görev kurulur (`cron`). Görev, bu aracın kurduğu kayıtların listede olup
  olmadığına bakar. Yerindeyse hiçbir şey yapmaz.
- Kayıtlar silinmişse, aynı kayıtları bilgisayarınızdan aktarılan listeyle geri ekler. Bu aşağıdaki koşullarla olur:
  - Liste dosyaları en az 2 dakikadır değişmemiş olmalı (yazıcı hâlâ indiriyor olabilir).
  - Yazıcı baskıda olmamalı. Baskı varsa bitmesini bekler.
  - Yeni dosyalar baştan sona denetlenir; eski dosyaların yedeği alınır (son 3 yedek tutulur).
- Belirli bir resmi listeye eklenemezse (örneğin Creality kopyaladığımız Generic kayıtlardan birini kaldırdıysa),
  kayıt dosyasına **FAILED** yazar. Sonra o listeye hiç dokunmaz; liste yeniden değişince tekrar dener. Sebebini görmek
  için `Install-K2CustomFilamentBrands.cmd` çalıştırın; `SKIP` satırları neyin eksik olduğunu söyler.
- Creality Print'te filament ekleyip `Install-K2CustomFilamentBrands.cmd` ile güncellediğinizde, otomatik onarım da yeni
  listeyi kullanmaya başlar.

Yazıcıdaki yeri: `/mnt/UDISK/k2-custom-filament-brands/`. Kayıt dosyası: `autorepair.log`. Kayıt yalnızca bir şey
yaptığında yazılır. Durumu görmek için (SSH):
`python3 /mnt/UDISK/k2-custom-filament-brands/k2cfb_autorepair.py --check`

**Firmware güncellemesinden sonra** zamanlanmış görev büyük ihtimalle silinir (`/etc` altında durur). Markaları kurduktan
sonra `Enable-K2AutoRepair.cmd` dosyasını bir kez daha çalıştırın.

## Kaldırma ve geri alma

| Dosya | Ne yapar |
|---|---|
| `Uninstall-K2CustomFilamentBrands.cmd` | **Yalnızca bu aracın eklediği** kayıtları kaldırır. Creality ve Generic kayıtlara dokunmaz. Otomatik onarım açıksa onu da kapatır. |
| `Restore-K2Backup.cmd` | Yazıcıdaki **en son yedeği** olduğu gibi geri koyar (bir şeyler ters giderse). |
| `Enable-K2AutoRepair.cmd` / `Disable-K2AutoRepair.cmd` | [Otomatik onarımı](#otomatik-onarım-isteğe-bağlı) açar / kapatır. |

Yedekler:
- **Yazıcıda:** `/mnt/UDISK/creality/userdata/box_backup_k2cfb_<tarih>/`
- **Bilgisayarda:** `Belgeler\K2CustomFilamentBrands\backups\<tarih>\`

---

## Kullanırken yaşadıklarımız

İlk sürümden bu yana bir K2 Pro'da gördüklerimiz. Benzer bir şey yaşarsanız önce buraya bakın.

**Markalar birkaç gün sonra kendiliğinden kayboldu.**
Sebep, Creality'nin yeni resmi malzeme listesi. Yazıcı her yeni listeyi buluttan indirip `material_database.json` ve
`material_option.json` dosyalarının tamamının üzerine yazıyor. Bizim gözlemimizde bu 1-5 günde bir oldu; bir keresinde
iki liste arasında yalnızca ~25 saat vardı. Listede yalnızca resmi Creality ve Generic kayıtlar kalıyor. Çözüm: aracı
yeniden çalıştırmak ya da [otomatik onarımı](#otomatik-onarım-isteğe-bağlı) açmak. Aynı yöntemi kullanan kişisel bir
sürüm, bir K2 Pro'da Kasım-Aralık 2026 boyunca her liste güncellemesinden sonra markaları geri ekledi; sonuç elle yapılan
kurulumla bayt bayt aynıydı. Bu paketteki sürüm, yazıcıdan alınmış gerçek liste dosyalarıyla bilgisayarda test edildi;
gerçek bir yazıcıda henüz çalıştırılmadı. Açtıktan sonra ilk günlerde `autorepair.log` dosyasına bakın.

**Markalar bu sefer 12 saat geri gelmedi (Aralık 2026).**
Aralık ortasından beri yazıcı yeni listeyi indirince `material_option.json` dosyasını **siliyor** ve ancak ekranda malzeme
sayfası açıldığında yeniden yazıyor. Bir keresinde dosya 12 saat yoktu. Otomatik onarımın ilk sürümü bu dosyayı
bekliyordu, markalar da o süre boyunca geri gelmedi. 1.1.0'dan itibaren araç bu dosya yoksa onu veritabanından kendisi
üretiyor. Ürettiği dosya, yazıcının kendi ürettiğiyle 4 farklı kopyada birebir aynı çıktı. Kayıtta
`option file missing (rebuilt from the database)` görürseniz bu durum yaşanmış ve düzeltilmiş demektir.

**Firmware güncellemesinden sonra liste sıfırlandı.**
İki ayrı firmware güncellemesinde de liste resmi haline döndü. Root parolası değişmedi, yalnızca aracı yeniden çalıştırmak
yetti. Güncellemelerden biri CFS firmware'ini de güncelledi; sonrasında CFS'de hata görmedik.

**CFS bir yuvaya filamenti çekmedi, motor ters döndü. Sebebi bu araç mı?**
Yazıcı kayıtlarını (klippy.log) inceledik; **araçla bağlantısı yok**. Aynı yuvada aynı davranış, araç hiç kullanılmadan
önceki günlerde de kayıtlıydı. Bu aracın kayıtlarına atanan yuvalar sorunsuz yüklendi, ardından 4 renkli bir baskı hatasız
bitti. CFS'yi kapatıp açmak düzeltti. Kayıtlarda bir kez de CFS ile iletişim ~70 saniye koptu; tekrarlarsa CFS kablosunu
kontrol edin. Yine de şüpheleniyorsanız `Uninstall-K2CustomFilamentBrands.cmd` listeyi kurulum öncesi haline getirir.

**Creality Print 7.3'e geçince.**
- 7.3 ayarlarını yeni bir klasörde tutuyor (`%APPDATA%\Creality\Creality Print\7.3`). Araç her zaman en yeni klasörü
  okur; 7.3 ile test edildi (21 filament ailesi, kimlikler aynı).
- **K2 Pro kullanıcıları için uyarı (bu araçla ilgisi yok):** 7.3'ün "kaybolan G-code'u onar" özelliği, özel filament
  profillerindeki boş *Filament başlangıç G-code*'unu **K2 Plus sürümüyle** doldurdu. Bu sürümde `G1 X205 Y345` diye bir
  park hareketi var; K2 Pro'nun Y ekseni 332 mm'de bitiyor. 7.3'e geçtiyseniz özel profillerinizde bu satırı arayın.
  Varsa, aynı türdeki resmi K2 Pro profilindeki kısa başlangıç G-code'uyla değiştirin. Bu araç G-code'u yazıcıya
  taşımaz, yalnızca ekran kaydını oluşturur.

**Creality bulutu "1088 Please do not repeat the same operation" diyor.**
Creality Print'te kısa sürede çok sayıda profil oluşturmak veya kaydetmek hesabı birkaç gün kısıtlayabiliyor. Bu araç
bulut profillerinize dokunmaz, yalnızca okur.

---

## Sorun giderme (SSS)

**"running scripts is disabled on this system"**
`.ps1` dosyasını doğrudan çalıştırmayın; `.cmd` dosyalarını kullanın. Bunlar Windows ayarınızı değiştirmeden yalnızca o çalıştırma için izin verir.

**"Windows bilgisayarınızı korudu"**
**Ek bilgi → Yine de çalıştır**. İnternetten indirilen dosyalar için normal bir uyarıdır.

**Posh-SSH yüklenemedi**
İnternet bağlantınızı kontrol edin. Şirket ağındaysanız engellenmiş olabilir. Elle yüklemek için PowerShell'de:
`Install-Module Posh-SSH -Scope CurrentUser`

**"SSH baglantisi kurulamadi"**
Root erişimi açık mı, IP doğru mu, parolayı ekrandaki gibi mi girdiniz? Yazıcı ve bilgisayar aynı ağda mı?

**"SKIPPED … filament type 'XYZ' has no matching printer entry"**
Profilinizin türünü yazıcıdaki bir Generic türle eşleştiremedik. Creality Print'te profilin **Tür** alanını
desteklenen bir türe çevirin: PLA, PLA-CF, ABS, ABS-CF, ASA, PETG, PETG-CF, PET, PA, PA-CF, PC, PC-CF, TPU, PP, PVA, BVOH, HIPS.

**"SKIP … printer has no single 'Generic …' entry to copy"**
Yazıcınızın listesinde o Generic kayıt yok (diğer K2 modellerinde liste farklı olabilir). Profilin türünü değiştirin
ya da bir Issue açın.

**"SKIP … this name is already used by another entry"**
Filamentinizin adı ekranda zaten var olan bir adla aynı. Creality Print'te profil adını değiştirin.

**HIPS (veya başka özel tür) ekranda/CFS'de sorun çıkarıyor**
`tools\build_custom_spec.ps1` dosyasını Not Defteri ile açın, `$screenTypeOverride = @{ 'HIPS' = 'HIPS' }`
satırındaki ikinci `'HIPS'` değerini `'ABS'` yapın ve aracı tekrar çalıştırın.

**Markalar ekranda görünmüyor**
Yazıcıyı yeniden başlatın. Firmware güncellemesi olduysa aracı tekrar çalıştırın. Sonuç satırında `skipped=` sıfırdan büyükse yukarıdaki maddelere bakın.

**Markalar birkaç günde bir kayboluyor**
Creality yeni resmi liste göndermiş. Aracı tekrar çalıştırın ya da `Enable-K2AutoRepair.cmd` ile otomatik onarımı açın.

**Otomatik onarım açık ama markalar geri gelmedi**
SSH ile `cat /mnt/UDISK/k2-custom-filament-brands/autorepair.log` dosyasına bakın:
- `FAILED` görüyorsanız `Install-K2CustomFilamentBrands.cmd` çalıştırıp `SKIP` satırlarını okuyun.
- Kayıt boşsa, firmware güncellemesi görevi silmiş olabilir. `Enable-K2AutoRepair.cmd` dosyasını tekrar çalıştırın.
- Baskı sırasında onarım yapılmaz; baskı bitince en geç 10 dakika içinde yapılır.

**"Yazici bu sirada listeyi degistirdi"**
Yazıcı tam o sırada buluttan profil indirmiş. Bir dakika bekleyip tekrar çalıştırın.

**Birden fazla Creality hesabı**
Araç en çok özel profili olan hesabı seçer ve diğerlerini uyarıyla gösterir. Başka bir hesap için
`tools\K2CustomMaterials.ps1 -UserFolder <klasör adı>` kullanın.

---

## Nasıl çalışır? (teknik)

- `tools\build_custom_spec.ps1`: `%APPDATA%\Creality\Creality Print\<sürüm>\user\<hesap>\filament\` altındaki,
  üst profili boş özel filamentleri okur, filament ailesine göre gruplar ve `custom_spec.json` üretir.
- `tools\printer_material_install.py`: Yazıcının kendi `python3`'ü ile çalışır. Aynı türdeki Generic kaydı kopyalar;
  kimlik, marka, ad, sıcaklık aralığı, yoğunluk, nozül listesi ve eşleşen ayarları değiştirir. Yeni dosyaları yalnızca
  `/tmp` altına yazar.
- `tools\K2CustomMaterials.ps1`: Yedekler, yükler, dener, onay alır. Canlı dosyalar o arada değişmediyse yerine koyar
  ve yazıcıdan geri okuyarak doğrular.
- `tools\k2cfb_autorepair.py`: İsteğe bağlı otomatik onarım. Yazıcıda `cron` ile 10 dakikada bir çalışır. Kayıtlar
  silinmişse, yukarıdaki kurulum betiğini aynı denetimlerle çalıştırır; yazıcı boştaysa ve dosyalar değişmediyse yerine koyar.
- **Yazıcıdaki dosyalar:** `/mnt/UDISK/creality/userdata/box/material_database.json` (malzeme listesi),
  `material_option.json` (ekrandaki marka → tür → ad listesi), `k2_custom_filament_brands.json` (bu aracın eklediklerinin kaydı).
  Otomatik onarım açıksa: `/mnt/UDISK/k2-custom-filament-brands/` (betikler, liste kopyası, `autorepair.log`, `backup/`) ve
  `/etc/crontabs/root` içinde bir satır.
- **Bilgisayarda:** `Belgeler\K2CustomFilamentBrands\`: `custom_ids.json` (sabit kimlikler; silmeyin), `custom_spec.json`,
  `settings.json` (son IP), `backups\`.

## Elle kurulum (Mac / Linux / betik kullanmadan)

Adım adım rehber: **[docs/manual-install.md](docs/manual-install.md)**

## Katkı ve geri bildirim

Başka bir K2 modelinde denediyseniz sonucu bir [Issue](../../issues) ile paylaşın: yazıcı modeli, firmware sürümü,
`-DryRun` çıktısı. Ekran görüntüleri çok işe yarar.

## Lisans ve sorumluluk reddi

[MIT Lisansı](LICENSE). Bu yazılım "olduğu gibi" sunulur. Yazıcınıza, filamentinize veya garantinize gelebilecek
zararlardan geliştiriciler sorumlu tutulamaz. "Creality", "K2" ve diğer marka adları sahiplerine aittir; bu proje
onlarla bağlantılı değildir.
