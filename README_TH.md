# Role & Roll — Owlbear Rodeo Port v1.1.0

พอร์ตชุมชนที่ไม่เป็นทางการ จาก Role & Roll Foundry VTT 1.1.8 ที่ผู้ใช้ให้มา
เครดิตระบบ: BGN Squad; ตัวระบบ Foundry VTT: Nephele Interactive
สิทธิ์ตาม LICENSE.txt: ใช้เล่นเกมได้ ทั้งเกมฟรีและเกมมีค่าใช้จ่าย ห้ามขายตัวระบบ
หรือแจก/รวมระบบเป็นสินค้าชำระเงินโดยไม่มีหนังสืออนุญาตตามเงื่อนไขต้นฉบับ

## ติดตั้งสำหรับเล่นออนไลน์กับกลุ่ม (แนะนำ)
1. นำ ZIP ที่มี manifest.json, index.html, app.js, background.html ฯลฯ อยู่ในรากไฟล์ ไปอัปโหลดกับบริการ Static Hosting ที่มี HTTPS เช่น Cloudflare Pages (Direct Upload) หรือบริการอื่นที่รองรับไฟล์สถิต
2. Cloudflare: เปิด dashboard → Workers & Pages → Create application → Pages (Continue to Pages ถ้ามี) → Drag and drop your files → ตั้งชื่อโปรเจกต์ → อัปโหลด ZIP → Deploy site
3. เปิด URL ที่โฮสต์ให้ และตรวจว่า URL + /manifest.json แสดงข้อมูล JSON ได้โดยตรง เช่น https://YOUR-PROJECT.pages.dev/manifest.json (ตัวอย่าง ไม่ใช่ลิงก์ที่เปิดใช้งานแล้ว)
4. ในโปรไฟล์ Owlbear Rodeo เลือก Add Extension และวาง HTTPS Manifest URL
5. เปิดหรือสร้าง Room → Extras → Extensions → เปิด Role & Roll — Community Port
6. ผู้เข้าร่วมห้องเปิด Extension จาก Action ด้านซ้ายบน หากต้องติดตั้งในโปรไฟล์ ให้ใช้ Manifest URL เดียวกัน
7. การอัปโหลดนี้ไม่มีข้อมูลตัวละคร มีเฉพาะไฟล์ Extension; อย่าอัปโหลด JSON ของตัวละครขึ้นโฮสต์

อ้างอิง:
- https://docs.owlbear.rodeo/extensions/tutorial-hello-world/install-your-extension/
- https://docs.owlbear.rodeo/extensions/tutorial-sharing-your-extension/hosting-your-extension/
- https://developers.cloudflare.com/pages/get-started/direct-upload/

หมายเหตุ: ห้ามเปิดไฟล์ index.html โดยดับเบิลคลิกด้วย file:// เพราะอาจติดข้อจำกัดของเบราว์เซอร์ ใช้ HTTP server หรือ HTTPS host แทน

## ทดลองในเครื่อง
แตก ZIP ไปโฟลเดอร์ใหม่ ใช้ Python 3 แล้วดับเบิลคลิก Start_Windows.bat หรือรัน
`python server.py`
เปิด http://localhost:5173/ ในเบราว์เซอร์เพื่อทดลองชีทและ dice pool
ติดตั้ง URL `http://localhost:5173/manifest.json` ใน Owlbear Rodeo เพื่อทดสอบจากเครื่องเดียว
ถ้าเบราว์เซอร์จำกัด localhost ให้ใช้ HTTPS hosting
**localhost ไม่ใช่ลิงก์ออนไลน์สำหรับผู้เล่นเครื่องอื่น** ปิดเซิร์ฟเวอร์ด้วย Ctrl+C

## วิธีใช้งาน
- เลือกตัวละครจากเมนูชีทในเครื่อง / สร้างใหม่ / นำเข้า JSON / ส่งออก JSON
- Attributes: 9 ค่า, Ability: 31 ค่า แบ่ง Academic, Intuition, Physical ตาม template.json ต้นฉบับ
- ตั้งค่า Dice และติ๊ก Succeed แล้วกดทอย; Ability ที่ใช้ Attribute แบบ Select ให้เลือกก่อน
- ในหน้า Dice Control สามารถจ่าย WP (1 WP = 1 automatic success) และแก้หน้า 2–5 ของแต่ละเต๋าเป็น + หรือ −
- ผล 1 = success; ผล 6 = success + bonus d6 ที่ระเบิดซ้ำได้; เครื่องหมาย +/− ทำงานตามอัลกอริทึม Foundry 1.1.8
- GM ตั้ง Session Abilities ของทั้งห้องได้จากแท็บ Session (Single, All/Dual, Select)
- HP max = 10 + 2 × Toughness dice + 3 เมื่อ Toughness Succeed + 2 × (Level − 1)
- WP max = 8 + Sanity dice + 2 เมื่อ Sanity Succeed + (Level − 1)
- Mental max แก้ได้เอง; HP/WP max คำนวณอัตโนมัติ; ชีทใหม่เริ่มด้วยค่าที่คำนวณได้จริง
- สกิล อุปกรณ์ จำนวน น้ำหนัก คำอธิบาย และประวัติ/สถานะต่าง ๆ
- Initiative = Reflex + Dexterity; คะแนนเท่ากับ successes + จำนวนเต๋า x 0.01 ตาม Foundry ต้นฉบับ
- Public rolls ส่งผลด้วย SDK Broadcast และแสดงป๊อปอัพแก่ผู้เข้าห้องที่เปิด Extension รุ่นนี้; Private results แสดงเฉพาะผู้ทอย (แต่การหัก WP หรือบันทึก initiative ของชีทที่เชื่อมโทเคนเป็นข้อมูลร่วม)
- ผลล่าสุด 40 รายการต่อห้องใน localStorage หากเบราว์เซอร์อนุญาต

## เชื่อมชีทกับโทเคน
1. นำโทเคนรูปภาพลง Character layer ของ Scene และเลือก 1 ตัว
2. กด “บันทึกชีทนี้ลงโทเคน” เพื่อคัดลอกชีทในเครื่อง (โทเคนที่มีชีทแล้วไม่ถูกเขียนทับ)
   หรือ “เปิดชีทโทเคนที่เลือก” เพื่อสร้าง/เปิดชีทที่อยู่ในโทเคน
3. แก้ข้อมูลแล้วกด “บันทึก”; ข้อมูลจะอยู่ใน metadata ของโทเคนนั้น
4. ผู้เล่นที่เข้าถึงโทเคนและมีสิทธิ์แก้ไขของ Owlbear จึงจะบันทึกได้
5. หากมีผู้แก้ก่อน จะมีข้อความให้โหลดล่าสุดหรือสำเนาฉบับของตนลงเครื่อง
6. หากย้าย Scene ให้ส่งออก JSON ก่อนถ้าต้องการใช้ชีทเดียวกันบนโทเคนใหม่; ชีทในโทเคนไม่ใช่ฐาน Actor กลางแบบ Foundry
7. แท็บ Initiative แสดงลำดับโทเคนที่บันทึกคะแนนไว้ใน Scene ปัจจุบัน (ยังไม่มีระบบเดินรอบ/เทิร์นอัตโนมัติ)
8. ไม่เก็บข้อมูลลับ GM ไว้ในชีทที่แชร์บนโทเคน เพราะ metadata ไม่ใช่ที่เก็บความลับ

## การนำเข้าจาก Foundry
Export Actor เป็น JSON จาก Foundry แล้วนำเข้าไฟล์ผ่านปุ่ม “นำเข้า”
รองรับชื่อ ค่าสถานะ Attributes/Abilities, Skills, Equipment (embedded items), Notes
และค่าที่อยู่ใน system ของ Actor ตาม template ที่แนบมา
ไม่รองรับ Foundry world database, compendium LevelDB, รูปภาพ/โทเคนของ Foundry หรือ Journal โดยตรง
หาก JSON ใช้ field ที่ไม่อยู่ใน schema นี้ จะไม่ถูกย้ายไปด้วย

## ข้อจำกัดและความแตกต่าง
- เป็น Extension ไม่ใช่ Foundry Game System และไม่ใช้ Dice So Nice: ใช้ Dice+ แบบ 3D เมื่อเชื่อมต่อ หรือใช้ตัวทอย 2D ในตัวเมื่อต้องการ
- ต้องมีโฮสต์ manifest เพื่อใช้งานร่วมกันจริง; ไฟล์นี้ยังไม่ได้เผยแพร่หรือทดสอบในห้อง Owlbear จริง
- ข้อมูลตัวละครในเครื่องขึ้นกับเบราว์เซอร์/โฮสต์ ควรสำรอง JSON; ข้อมูลบนโทเคนจำกัดขนาดฉบับนี้ 12 KB ต่อชีท
- การทอยจำกัด dice pool 500 ลูกและ 1,000 ผลต่อการทอยหนึ่งครั้ง ป้องกันลูปยาวผิดปกติ ถ้าเกิน ระบบยกเลิกผลและไม่หัก WP
- UI พัฒนาใหม่ให้ใช้ใน popover ของ Owlbear; ชื่อกลุ่ม/ค่าสถานะอ้างอิงจากรหัสและภาษาของต้นฉบับ
- กติกา Select นับ Succeed ของ Attribute ทุกตัวที่กำหนดตามพฤติกรรมของโค้ดต้นฉบับ แม้เลือก dice จากตัวเดียว


## ใหม่ใน v1.1.0 — Dice+ 3D และป๊อปอัพ

1. ติดตั้ง Dice+ (Missing Link Dev) จาก https://extensions.owlbear.rodeo/dice-plus หรือใช้ Manifest URL https://dice-plus.missinglinkdev.com/manifest.json
2. เปิดใช้งานทั้ง Role & Roll และ Dice+ ใน Room เดียวกัน พร้อมเลือก d6 ตัวเลขมาตรฐาน 1–6 ใน Dice Bag ของ Dice+ (ห้ามเลือก d6 ที่ใช้หน้าข้อความหรือแต้มพิเศษ)
3. กดทอยจาก Attribute, Ability หรือ Initiative ในชีท Role & Roll แล้วเลือก Dice+ · 3D
4. ระบบเช็กความพร้อมของ Dice+ ในเครื่องผู้ทอย จากนั้นทอย d6 จริงผ่าน API ทีละรอบ
5. หากมี R จาก 6 หรือจากการคัดลอกด้วย + ระบบจะส่งคำขอทอยลูกเพิ่มโดยอัตโนมัติ และคำนวณผลด้วยกติกา R&R เดิม
6. อย่าปิดหน้าชีทระหว่างทอยจนกว่าผลสุดท้ายจะเสร็จ ถ้า Dice+ ไม่ตอบหรือส่งผลไม่ถูกต้อง ระบบจะแจ้งข้อผิดพลาดและไม่ทอยซ้ำเองหรือหัก WP
7. ผลสุดท้ายแสดงป๊อปอัพ R&R (สำเร็จ, R, Succeed, WP, Initiative, หน้าลูกเต๋า) ไม่แสดงผลรวมแต้ม d6 ของ Dice+ ที่ไม่ตรงกับกติกา R&R
8. Public: เห็น 3D ตามการตั้งค่า Dice+ ของแต่ละผู้เล่น และเห็นป๊อปอัพ R&R รุ่นใหม่; Private: เฉพาะตัวผู้ทอย
9. หากไม่มี Dice+ สามารถเลือก Role & Roll · 2D ได้เอง ป๊อปอัพยังใช้ได้ในห้อง Owlbear
10. หากป๊อปอัพเปิดไม่ได้ ระบบจะพยายามแจ้งเตือนข้อความของ Owlbear แทน
11. การจัดหน้าพิเศษ +/− ยังคงกำหนดและประเมินใน Role & Roll ตามผลเลข 2–5 จริงที่ Dice+ ส่งกลับมา; รูปลูกเต๋า 3D ไม่เปลี่ยนเป็นสัญลักษณ์ +/− เฉพาะแต่ละลูกโดยอัตโนมัติ
12. แบ่งทอยครั้งละไม่เกิน 100 ลูก เมื่อเกินขีดจำกัดของ Dice+ ในหนึ่งคำขอ โดยนับผลรวมของทั้งรอบ R&R ก่อนแก้เครื่องหมาย +/−
13. ถ้าผู้เล่นตั้ง Dice+ เป็น Math Only หรือ Results Only การแสดง 3D จะขึ้นกับโหมดของ Dice+ บนเครื่องนั้น

พอร์ตอาศัย Broadcast API ที่ Dice+ เผยแพร่: https://dice-plus.missinglinkdev.com/learn-more
ผ่าน unit tests และ browser smoke test ที่จำลอง Owlbear SDK และ Dice+ ตามรูปแบบ API ที่เผยแพร่ ยังไม่ได้ยืนยันการทำงานในห้อง Owlbear/Dice+ จริง

## สำหรับ GitHub Repository ของ Phumipath520/2

หากใช้ ZIP เวอร์ชันสำหรับ GitHub Repository 2: แตก ZIP แล้วอัปโหลดทุกไฟล์ที่อยู่ในราก ZIP ไปแทนที่ไฟล์เดิมใน branch main ของ https://github.com/Phumipath520/2 แล้ว Commit (ไม่ต้องลบ Repository)
เปิด GitHub Pages (Deploy from a branch → main → /(root)) หากยังไม่ได้เปิด
Manifest เดิม: https://phumipath520.github.io/2/manifest.json
URL สำรองกรณี Owlbear เก็บ manifest เดิม: https://phumipath520.github.io/2/manifest-v1.1.0.json
หากใช้ URL สำรอง ให้ปิดหรือนำ Extension รุ่นเดิมออกจากห้องก่อน เพื่อไม่ให้ background listeners ทำงานซ้ำ
Manifest ใน ZIP สำหรับ GitHub 2 ใช้เส้นทาง /2/ โดยจงใจ หากนำไปโฮสต์ที่รากโดเมนอื่น ต้องปรับ manifest ให้ตรงกับตำแหน่งไฟล์
