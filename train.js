 
 // TASK E: 

// Shunday function tuzing, u bitta string argumentni
//  qabul qilib osha stringni teskari qilib return qilsin.
// MASALAN: getReverse("hello") return qilsin "olleh



function getReverse(str) { // function — funksiya, getReverse — buni nomi ga belgilab oldik , str — string argument ni bildiradi
  let result = ""; // let — o‘zgaruvchi yaratyabdi , result — natijani saqlayabdi 

  for (let i = str.length - 1; i >= 0; i--) { // loop oxirgi belgidan birinchi belgigacha yuryapti..
    result = result + str[i]; // str[i] — belgi, natijaga qo‘shiladi va bizga usha natijani qaytaryapti
  }

  return result; // teskari stringni funksiya natijasi sifatida qaytaryapti 
}

console.log(getReverse("jack")); // console.log — natijani chiqaryapti va javob: kcaj yani teskari qlib qaytaryapti..
