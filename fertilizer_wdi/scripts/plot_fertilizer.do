version 17.0
args project_dir
if "`project_dir'" != "" cd "`project_dir'"
clear all
set more off
set scheme s2color
graph set window fontface "Microsoft YaHei"

use "data/intermediate/fertilizer_panel.dta", clear
isid iso3 year
assert _N == 644
quietly summarize fertilizer_kg_per_ha
local top = ceil(r(max) / 200) * 200

* 按确认的名单顺序绘图，保留缺失年份并断线。
local codes USA CAN GBR DEU FRA ITA ESP NLD CHE SWE JPN CHN IND BRA
local graphs
foreach code of local codes {
    quietly levelsof country if iso3 == "`code'", local(country_name) clean
    local color "18 103 130"
    if "`code'" == "CHN" local color "166 61 64"
    twoway line fertilizer_kg_per_ha year if iso3 == "`code'", sort cmissing(n) ///
        lcolor("`color'") lwidth(medthick) title("`country_name'", size(medsmall)) ///
        xlabel(1980(10)2020, labsize(small)) xscale(range(1980 2025)) ///
        ylabel(0(200)`top', angle(horizontal) labsize(small) grid) yscale(range(0 `top')) ///
        xtitle("") ytitle("") graphregion(color(white)) plotregion(color(white)) ///
        name(g`code', replace) nodraw
    local graphs `graphs' g`code'
}
graph combine `graphs', cols(3) xcommon ycommon graphregion(color(white)) ///
    title("14 国化肥使用强度（1980–2025）") ///
    l1title("化肥使用量（千克／公顷耕地）") b1title("年份") ///
    note("来源：世界银行 WDI") xsize(10) ysize(10)
graph export "output/fertilizer_stata.png", width(2160) replace


