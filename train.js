//. TASK K: 

// Shunday function yozing, u string qabul qilsin va
//  string ichidagi unli harflar sonini qaytarsin.
// MASALAN: countVowels("string") return 1;

function countVowels(str) {
	const vowels = str.match(/[aeiou]/gi);
	return vowels ? vowels.length : 0;
}

console.log(countVowels(" whatsUp man ")); // 3

// countVowels funksiyasi string qabul qilib, ichidagi unli harflar sonini hisoblayabdi.
// match(/[aeiou]/gi) barcha unli harflarni topadi; g — barchasini, i — katta-kichik harflarni farqlamasdan qidiradi.
// Unlilar topilsa, ularning soni qaytariladi; topilmasa 0 qaytariladi.
// console.log funksiyani misol matn bilan chaqirib, natijani konsolga chiqaradyapti va bizning natijamiz 3










// TASK E: 

// Shunday function tuzing, u bitta string argumentni
//  qabul qilib osha stringni teskari qilib return qilsin.
// MASALAN: getReverse("hello") return qilsin "olleh



// function getReverse(str) { // function — funksiya, getReverse — buni nomi ga belgilab oldik , str — string argument ni bildiradi
//   let result = ""; // let — o‘zgaruvchi yaratyabdi , result — natijani saqlayabdi 

//   for (let i = str.length - 1; i >= 0; i--) { // loop oxirgi belgidan birinchi belgigacha yuryapti..
//     result = result + str[i]; // str[i] — belgi, natijaga qo‘shiladi va bizga usha natijani qaytaryapti
//   }

//   return result; // teskari stringni funksiya natijasi sifatida qaytaryapti 
// }

// console.log(getReverse("jack")); // console.log — natijani chiqaryapti va javob: kcaj yani teskari qlib qaytaryapti..





 // TASK F:


// Yagona string argumentga ega findDoublers nomli function tuzing
// Agar stringda bittadan ortiq bir xil harflar ishtirok etgan bo'lsa
// true yokida false natija qaytarsin.

// MASALAN: findDoublers("hello"); natija true qaytadi.
//  Sababi ikki marotaba takrorlangan 'll' harfi mavjud!

// findDoublers — bu funksiya
// str — tekshiriladigan string argument ni bildiradi
// function findDoublers(string) {
//   // Oldin uchragan harflarni saqlaydigan to'plam
//   const seen = new Set();

//   // Stringdagi har bir belgidan o'tadi
//   for (let i = 0; i < string.length; i++) {
//     const letter = string[i];

//     // Agar bu harf oldin uchragan bo'lsa, takrorlanganini topdik
//     if (seen.has(letter)) {
//       return true;
//     }
//     // Hozirgi harfni keyingi tekshiruvlar uchun saqlaydi
//     seen.add(letter);
//   }
 
//   // Takrorlangan harf topilmadi
//   return false;
// }

// console.log(findDoublers("hello")); // true
// console.log(findDoublers("world")); // false
// console.log(findDoublers("abca"));  // true