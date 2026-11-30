# Film retitles: search-first (audit fix 1, 1 Dec 2026)
In YouTube Studio: open the film, tap the pencil, then the Title. Replace the title, then add the new first line at the very top of the description (above "🎥 Watch the full movies").

| Film | Find (current title) | Replace with | title.py |
|---|---|---|---|
| Musa EN (I9d00aHMQrQ) | The Sea Split… and Pharaoh Drowned \| Prophet Musa (AS) Full Story | Prophet Musa (AS) Full Movie: The Sea Split, Pharaoh Drowned | 80* |
| Yusuf EN (2l7eG427nRY) | His Brothers Threw Him in a Well… He Became King \| Prophet Yusuf (AS) Full Story | Prophet Yusuf (AS) Full Movie: From a Well to a Palace | 80* |
| Sulaiman EN (rdLEJPHlQi8) | 1 Ant Spoke, 1 Prophet Smiled: Sulaiman (AS) \| EP 3 | Prophet Sulaiman (AS) Full Movie: The Ant and the Queen | 80* |
| Ibrahim EN (4FWmNlF2mn0) | 1 Blazing Furnace, 0 Burns: Prophet Ibrahim (AS) \| EP 4 | Prophet Ibrahim (AS) Full Movie: Thrown Into the Fire | 80* |
| Dinar EN (9fZ2IGiCsiE) | The Miracle of the 1,000 Dinars in the Sea \| True Hadith Story | 1,000 Dinars Hadith Full Movie: Delivered by the Sea | 94 |
| Musa UR (h59TV5hdSew) | Hazrat Musa AS Aur Firaun Ka Mukammal Waqia \| Full Movie in Urdu | Hazrat Musa AS Ka Waqia Full Movie: Firaun Aur Darya | 76* |
| Yusuf UR (DSOlTSSiRHs) | Qasas ul Anbiya EP 2: Hazrat Yusuf AS Ka Mukammal Waqia \| Full Movie in Urdu/Hindi | Hazrat Yusuf AS Ka Waqia Full Movie: Kunwen Se Takht Tak | 76* |
| Sulaiman UR (s_Ja6UvoWRQ) | 1 Chiyunti Boli, Nabi Muskuraye: Hazrat Sulaiman AS \| EP 3 | Hazrat Sulaiman AS Ka Waqia Full Movie: Malika Saba | 76* |
| Ibrahim UR (gWCj2hJ48oE) | Namrood Ne Aag Mein Phenka, Par Ek Zakhm Na Aaya: Hazrat Ibrahim AS EP 4 | Hazrat Ibrahim AS Ka Waqia Full Movie: Namrood Ki Aag | 76* |

*The only deduction is "no number or name": title.py does not count a prophet's name as a name. All titles are 51–60 characters, so they are not cut off in desktop search.

## New first description line (top of each description)
- Musa EN: The full story of Prophet Musa (AS) from the Quran: Pharaoh, the staff, and the sea that split. Full movie.
- Yusuf EN: The full story of Prophet Yusuf (AS) from Surah Yusuf: the well, the prison, and the palace of Egypt. Full movie.
- Sulaiman EN: The full story of Prophet Sulaiman (AS) from the Quran: the ant, the hoopoe and the Queen of Sheba. Full movie.
- Ibrahim EN: The full story of Prophet Ibrahim (AS) from the Quran: the idols, the fire that turned cool, and the Kaaba. Full movie.
- Dinar EN: The 1,000 dinars hadith (Sahih al-Bukhari 2291): a loan with only Allah as witness, delivered by the sea. Full short movie.
- Musa UR: Hazrat Musa AS ka mukammal waqia Quran se: Firaun, asa, aur darya ka phatna. Full movie Urdu/Hindi.
- Yusuf UR: Hazrat Yusuf AS ka mukammal waqia Surah Yusuf se: kunwan, qaid khana aur Misr ka takht. Full movie Urdu/Hindi.
- Sulaiman UR: Hazrat Sulaiman AS ka mukammal waqia Quran se: chiyunti, hudhud aur Malika Saba. Full movie Urdu/Hindi.
- Ibrahim UR: Hazrat Ibrahim AS ka mukammal waqia Quran se: but, Namrood ki aag aur Kaaba. Full movie Urdu/Hindi.
