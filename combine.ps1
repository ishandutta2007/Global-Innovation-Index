$map = @{
    "Switzerland" = "CHE"; "Sweden" = "SWE"; "United States" = "USA"; "Republic of Korea" = "KOR";
    "Singapore" = "SGP"; "United Kingdom" = "GBR"; "Finland" = "FIN"; "Netherlands" = "NLD";
    "Denmark" = "DNK"; "China" = "CHN"; "Germany" = "DEU"; "Japan" = "JPN";
    "France" = "FRA"; "Israel" = "ISR"; "Hong Kong (China)" = "HKG"; "Estonia" = "EST";
    "Canada" = "CAN"; "Ireland" = "IRL"; "Austria" = "AUT"; "Norway" = "NOR";
    "Belgium" = "BEL"; "Australia" = "AUS"; "Luxembourg" = "LUX"; "Iceland" = "ISL";
    "Cyprus" = "CYP"; "New Zealand" = "NZL"; "Malta" = "MLT"; "Italy" = "ITA";
    "Spain" = "ESP"; "United Arab Emirates" = "ARE"; "Portugal" = "PRT"; "Czech Republic" = "CZE";
    "Lithuania" = "LTU"; "Malaysia" = "MYS"; "Slovenia" = "SVN"; "Hungary" = "HUN";
    "Bulgaria" = "BGR"; "India" = "IND"; "Poland" = "POL"; "Croatia" = "HRV";
    "Latvia" = "LVA"; "Greece" = "GRC"; "Türkiye" = "TUR"; "Viet Nam" = "VNM";
    "Thailand" = "THA"; "Saudi Arabia" = "SAU"; "Slovakia" = "SVK"; "Qatar" = "QAT"
}

$old_data = Get-Content "GII_2011_2024_long_format.tsv"
$new_data = @()
$new_data += $old_data

$csv = Import-Csv "GII_2025.csv"
foreach ($row in $csv) {
    if ($row.Economy -and $map.ContainsKey($row.Economy)) {
        $country = $map[$row.Economy]
        $year = 2025
        $rank = $row.GII_Rank
        $score = $row.Score
        $new_data += "$country`t$year`t$rank`t$score"
    }
}

$new_data | Set-Content "GII_2011_2025_long_format.tsv"
