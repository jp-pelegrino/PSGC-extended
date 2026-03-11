# Philippine Standard Geographic Code (PSGC) API Documentation

## Overview

The **Philippine Standard Geographic Code (PSGC)** API allows users to access the official geographic classification system of the Philippines. It provides data about the country's regions, provinces, cities, municipalities, and barangays, organized by different PSGC versions, reflecting changes or updates over time.

## BaseURL
`https://classification.psa.gov.ph/psgc/`

## Version
-   [ Q4_2025](https://classification.psa.gov.ph/psgc/Q4_2025)
-   [ Q3_2025](https://classification.psa.gov.ph/psgc/Q3_2025)
-   [ July_2025](https://classification.psa.gov.ph/psgc/July_2025)
-   [ Q2_2025](https://classification.psa.gov.ph/psgc/Q2_2025)
-   [ Q1_2025](https://classification.psa.gov.ph/psgc/Q1_2025)
-   [ Q4_2024](https://classification.psa.gov.ph/psgc/Q4_2024)
-   [ Q3_2024](https://classification.psa.gov.ph/psgc/Q3_2024)
-   [ Q2_2024](https://classification.psa.gov.ph/psgc/Q2_2024)
-   [ April_2024](https://classification.psa.gov.ph/psgc/April_2024)
-   [ Q4_2023](https://classification.psa.gov.ph/psgc/Q4_2023)
-   [ Q1_2023](https://classification.psa.gov.ph/psgc/Q1_2023)
-   [ Q2_2021](https://classification.psa.gov.ph/psgc/Q2_2021)

## Endpoint

`GET {baseURL}/{version}/{level}?token={your_token}`

## Required Path Parameters

**version**: The PSGC version to access (e.g., Q2_2024).

---------------------------

**level**: The geographic level to retrieve:

-   all: To retrieve all PSGC.
-   regions: To retrieve all regions.
-   provinces: To retrieve all provinces.
-   municipalities: To retrieve all municipalities and cities.
-   barangays: To retrieve all barangays.
-   income_classification: To retrieve income classification for municipalities and cities.
-   urban_rural: To retrieve urban or rural classification.
-   city_class: To retrieve city classification data.

--------------------------

**token**: (Required) A unique access token to authenticate the request. The token should be passed as a query parameter.

## Available Endpoints by Level
|      Endpoint                          |      Description                                                                                  |      Sample URL                                                                                |
|----------------------------------------|---------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------|
|     {version}/psgc                     |     Retrieve all geographic   classifications (regions, provinces, municipalities, barangays).    |     https://classification.psa.gov.ph/psgc/Q2_2024/all?token={your_token}                      |
|     {version}/regions                  |     Retrieve all regions.                                                                         |     https://classification.psa.gov.ph/psgc/Q2_2024/regions?token={your_token}                  |
|     {version}/provinces                |     Retrieve all provinces.                                                                       |     https://classification.psa.gov.ph/psgc/Q2_2024/provinces?token={your_token}                |
|     {version}/municipalities           |     Retrieve all municipalities and   cities.                                                     |     https://classification.psa.gov.ph/psgc/Q2_2024/municipalities?token={your_token}           |
|     {version}/barangays                |     Retrieve all barangays.                                                                       |     https://classification.psa.gov.ph/psgc/Q2_2024/barangays?token={your_token}                |
|     {version}/income_classification    |     Retrieve income classification for   municipalities and cities.                               |     https://classification.psa.gov.ph/psgc/Q2_2024/income_classification?token={your_token}    |
|     {version}/urban_rural              |     Retrieve urban or rural   classification.                                                     |     https://classification.psa.gov.ph/psgc/Q2_2024/urban_rural?token={your_token}              |
|     {version}/city_class               |     Retrieve city classification data.                                                            |     https://classification.psa.gov.ph/psgc/Q2_2024/city_class?token={your_token}               |

**Note:** Replace `{version}` with the desired PSGC version, such as `Q2_2024`, `Q4_2023`, etc., and `{your_token}` with your actual access token.

## Query Parameters
|      Parameter     |      Type      |      Description                           |
|--------------------|----------------|--------------------------------------------|
|     bgy            |     string     |     Filter by   barangay code              |
|     mun            |     string     |     Filter by   municipality code          |
|     prv            |     string     |     Filter by   province code              |
|     reg            |     string     |     Filter by   region code                |
|     page           |     integer    |     Page number   for paginated results    |
|     page_size      |     integer    |     Number of   items per page             |


## Response Codes
|      Code     |      Description                                 |
|---------------|--------------------------------------------------|
|     200       |     Request was successful.                      |
|     400       |     Bad Request. Invalid parameters or query.    |
|     404       |     Resource not found.                          |
|     500       |     Internal Server Error. Unexpected issue.     |

## Sample Responses (Truncated)
1. **Regional Level** 
`{BaseURL}/psgc/Q4_2025/regions?token={token}`
```json
{
  "psgc_data": [
    {
      "psgc_code": "0100000000",
      "area_name": "Region I (Ilocos Region)",
      "correspondence_code": "010000000",
      "geographic_level": "Reg",
      "reg": 1,
      "prv": 0,
      "mun": 0,
      "bgy": 0,
      "old_name": "",
      "city_class": "",
      "income_classification": "",
      "urban_rural": "",
      "island_region": "L",
      "status": "",
      "version": "Q4_2025",
      "population_data": [
        {
          "code": "0100000000",
          "population": " 5,026,128 ",
          "year": 2015
        },
        {
          "code": "0100000000",
          "population": " 5,301,139 ",
          "year": 2020
        },
        {
          "code": "0100000000",
          "population": "5,342,453",
          "year": 2024
        }
      ]
    },
    ...
  ]
}
```

2. **Provincial Level**
`{BaseURL}/psgc/Q4_2025/provinces?token={token}`

```json
{
    "count": 117,
    "next": null,
    "previous": null,
    "results": {
        "psgc_data": [
            ...
            {
                "psgc_code": "0603000000",
                "area_name": "Iloilo",
                "correspondence_code": "063000000",
                "geographic_level": "Prov",
                "reg": 6,
                "prv": 30,
                "mun": 0,
                "bgy": 0,
                "old_name": "",
                "city_class": "",
                "income_classification": "1st",
                "urban_rural": "",
                "island_region": "V",
                "status": "",
                "version": "Q4_2025",
                "population_data": [
                    {
                        "code": "0603000000",
                        "population": " (excluding ILOILO CITY) 1,936,423 ",
                        "year": 2015
                    },
                    {
                        "code": "0603000000",
                        "population": " (excluding ILOILO CITY) 2,051,899 ",
                        "year": 2020
                    },
                    {
                        "code": "0603000000",
                        "population": "2,082,616",
                        "year": 2024
                    }
                ]
            },            
            {
                "psgc_code": "0631000000",
                "area_name": "City of Iloilo ",
                "correspondence_code": "063022000",
                "geographic_level": "City",
                "reg": 6,
                "prv": 310,
                "mun": 0,
                "bgy": 0,
                "old_name": "",
                "city_class": "HUC",
                "income_classification": "1st",
                "urban_rural": "",
                "island_region": "V",
                "status": "Capital",
                "version": "Q4_2025",
                "population_data": [
                    {
                        "code": "0631000000",
                        "population": " 447,992 ",
                        "year": 2015
                    },
                    {
                        "code": "0631000000",
                        "population": " 457,626 ",
                        "year": 2020
                    },
                    {
                        "code": "0631000000",
                        "population": "473,728",
                        "year": 2024
                    }
                ]
            },
            ...
        ]
    }
}
```

2.a. **Provincial with Regional Filtering (Region 6 or `reg=6`)**
`{BaseURL}/psgc/Q4_2025/provinces?reg=6&token={token}`
```json
{
    "count": 6,
    "next": null,
    "previous": null,
    "results": {
        "psgc_data": [
            {
                "psgc_code": "0600400000",
                "area_name": "Aklan",
                "correspondence_code": "060400000",
                "geographic_level": "Prov",
                "reg": 6,
                "prv": 4,
                "mun": 0,
                "bgy": 0,
                "old_name": "",
                "city_class": "",
                "income_classification": "1st",
                "urban_rural": "",
                "island_region": "V",
                "status": "",
                "version": "Q4_2025",
                "population_data": [
                    {
                        "code": "0600400000",
                        "population": " 574,823 ",
                        "year": 2015
                    },
                    {
                        "code": "0600400000",
                        "population": " 615,475 ",
                        "year": 2020
                    },
                    {
                        "code": "0600400000",
                        "population": "634,422",
                        "year": 2024
                    }
                ]
            },
            ...
        ]
    }
}
```

3. **Municipality Level with Province Filtering (Iloilo) or `prv=30`**
`{BaseURL}/psgc/Q4_2025/municipalities?prv=30&token={token}`
```json
{
    "count": 43,
    "next": null,
    "previous": null,
    "results": {
        "psgc_data": [
            {
                ...
            },
            ...
                        {
                "psgc_code": "0603037000",
                "area_name": "Pototan",
                "correspondence_code": "063037000",
                "geographic_level": "Mun",
                "reg": 6,
                "prv": 30,
                "mun": 37,
                "bgy": 0,
                "old_name": "",
                "city_class": "",
                "income_classification": "1st",
                "urban_rural": "",
                "island_region": "V",
                "status": "",
                "version": "Q4_2025",
                "population_data": [
                    {
                        "code": "0603037000",
                        "population": " 75,070 ",
                        "year": 2015
                    },
                    {
                        "code": "0603037000",
                        "population": " 78,298 ",
                        "year": 2020
                    },
                    {
                        "code": "0603037000",
                        "population": "78,919",
                        "year": 2024
                    }
                ]
            },
            ...
        ]
    }
}
```

4. **Barangay with Province (Iloilo or `prv=30`) and Municipality Filtering (Pototan or `mun=37`)**
`{BaseURL}/psgc/Q4_2025/barangays?prv=30&mun=37&token={token}`
```json
{
    "count": 50,
    "next": null,
    "previous": null,
    "results": {
        "psgc_data": [
            {
                "psgc_code": "0603037001",
                "area_name": "Abangay",
                "correspondence_code": "063037001",
                "geographic_level": "Bgy",
                "reg": 6,
                "prv": 30,
                "mun": 37,
                "bgy": 1,
                "old_name": "",
                "city_class": "",
                "income_classification": "",
                "urban_rural": "R",
                "island_region": "V",
                "status": "",
                "version": "Q4_2025",
                "population_data": [
                    {
                        "code": "0603037001",
                        "population": " 865 ",
                        "year": 2015
                    },
                    {
                        "code": "0603037001",
                        "population": " 999 ",
                        "year": 2020
                    },
                    {
                        "code": "0603037001",
                        "population": "1,019",
                        "year": 2024
                    }
                ]
            },
            ...
        ]
    }
}
```


5. **Barangay with Province filtering (City of Iloilo) or `prv=310`**
`{BaseURL}/psgc/Q4_2025/barangays?prv=310&muni=0&token={token}`
Special rule for City of Iloilo (`prv=310`): Since the city is not subdivided into municipalities, the `mun` parameter should be set to `0` to retrieve all barangays within the city.
```json
{
    "count": 180,
    "next": null,
    "previous": null,
    "results": {
        "psgc_data": [
            {
                "psgc_code": "0631000196",
                "area_name": "Pale Benedicto Rizal",
                "correspondence_code": "063022196",
                "geographic_level": "Bgy",
                "reg": 6,
                "prv": 310,
                "mun": 0,
                "bgy": 196,
                "old_name": "Mandurriao",
                "city_class": "",
                "income_classification": "",
                "urban_rural": "U",
                "island_region": "V",
                "status": "",
                "version": "Q4_2025",
                "population_data": [
                    {
                        "code": "0631000196",
                        "population": " 3,267 ",
                        "year": 2015
                    },
                    {
                        "code": "0631000196",
                        "population": " 3,030 ",
                        "year": 2020
                    },
                    {
                        "code": "0631000196",
                        "population": "3,151",
                        "year": 2024
                    }
                ]
            },
            ...
        ]
    }
}               

```