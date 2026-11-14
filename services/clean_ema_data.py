import re

def __regex_replace(text: str, search_regex: str, replace_text: str) -> str:
    p = re.compile(search_regex)
    return p.sub(replace_text, text)

def clean_ema_data(ema_id: int, text: str) -> str:
    match ema_id:
        case 52:
            text = __regex_replace(text, "17-mars-13", "17 Mar 2013")
        case 94:
            text = __regex_replace(text, "31 Jan\\. 1 Feb 2015", "31 Jan 2015")
        case 224:
            text = __regex_replace(text, "23-24 Mars 2019", "23 Mar 2019")
        case 227 | 228:
            text = __regex_replace(text, "13-14 Apr\\.2019", "13 Apr 2019")
        case 242:
            text = __regex_replace(text, "20.21 Jul\\. 2019", "20 Jul 2019")
        case 265:        
            text = __regex_replace(text, "18 Janv\\. 2020", "18 Jan 2020")
        case 306:
            text = __regex_replace(text, "16 - 17 SEP 2023", "16 Sep 2023")
        case 406:
            text = __regex_replace(text, "Jan 31.Feb 1 2026", "31 Jan 2026")
        case 408:
            text = __regex_replace(text, "07-08 Mar\\.2026", "07 Mar 2026")
        case 416:
            text = __regex_replace(text, "May 23-24 2026", "23 May 2026")
        case 432:
            text = __regex_replace(text, "31-01 Oct-Nov 2026", "31 Oct 2026")
    return text