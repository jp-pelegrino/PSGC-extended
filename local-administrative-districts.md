# Special Rule for Local Administrative Districts
The PSA PSGC API doesn't include administrative districts in their database. For example `City of Iloilo` classified as Highly Urbanized City (HUC) is tagged under `"prv": 310, "mun": 0, "bgy": 0` and not futher subdivided into its different districts with their own `mun` codes, resulting to its barangays to only tagged with the province-level PSGC code (prv).


## Geographic Districts and Zones for HUCs
Source: https://en.wikipedia.org/wiki/Administrative_divisions_of_the_Philippines
- City of Baguio [`"prv": 303, "mun": 0, "bgy": 0`]: 20 (Districts 1–20)
- City of Calbayog [`"prv": 304, "mun": 0, "bgy": 0`]: 3 (Calbayog, Oquendo, Tinambac)
- Davao City: 11 (Agdao, Baguio, Buhangin, Bunawan, Calinan, Marilog, Paquibato, Poblacion, Talomo, Toril, Tugbok)
- Iloilo City: 7 (Arevalo, City Proper, Jaro, La Paz, Lapuz, Mandurriao, Molo)
- Malaybalay: 5 (Basakan, North Highway, Poblacion, South Highway, Upper Pulangi)
- Manila: 16 (Binondo, Ermita, Intramuros, Malate, Paco, Pandacan, Port Area, Quiapo, Sampaloc, San Andres, San Miguel, San Nicolas, Santa Ana, Santa Cruz, Santa Mesa, Tondo)
- Samal: 3 (Babak, Kaputian, Peñaplata)
- Sorsogon City: 2 (Bacon, Sorsogon)
- Zamboanga City: 13 (Ayala, Baliwasan, Curuan, Islands, Labuan, Manicahan, Mercedes, Putik, Santa Barbara, Santa Maria, Tetuan, Vitali, Zamboanga Central)
