// 추가상품 목록 (index.html, detail.html 공통). 안내문과 같은 순서·문구. keep: f=냉동, c=냉장, r=실온
// 사진: img/<id>.jpg (목록), img/<id>_detail.jpg (상세)
var ITEMS = [
  { id: "kimchi",     name: "김치찌개",       sub: "420g · 1팩",          price: 6600,  keep: "f" },
  { id: "suyuk",      name: "삼겹 수육",      sub: "150g · 1인분",        price: 6500,  keep: "f" },
  { id: "jokbal",     name: "순살족발",       sub: "150g · 1팩",          price: 6500,  keep: "f" },
  { id: "pyeonyuk",   name: "순살편육",       sub: "150g · 1팩",          price: 6300,  keep: "f" },
  { id: "gochujang",  name: "비빔고추장소스", sub: "2kg 파우치",           price: 15900, keep: "c" },
  { id: "ojingeo",    name: "오징어젓",       sub: "250g",                price: 7900,  keep: "c" },
  { id: "ssiat",      name: "씨앗젓갈",       sub: "250g",                price: 8900,  keep: "c" },
  { id: "nakji",      name: "낙지젓",         sub: "250g",                price: 9900,  keep: "c" },
  { id: "honeystick", name: "꿀가득 허니스틱", sub: "15g × 10포",          price: 7200,  keep: "r" },
  { id: "macaron",    name: "마카롱",         sub: "초코·모카·산딸기 · 1개", price: 1700,  keep: "f" }
];
var KEEP = { f: "냉동", c: "냉장", r: "실온" };
