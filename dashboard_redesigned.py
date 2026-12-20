"""Responsive Global Vaccination & Disease Dashboard.
Run: streamlit run dashboard_redesigned.py
Place this file in the same project folder as cleaned_data/ and datasets/.
"""
from pathlib import Path
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="Global Vaccination & Disease Dashboard", page_icon="🌍", layout="wide", initial_sidebar_state="collapsed")
# Streamlit may preserve Python imports after updating the repository.
import importlib as _locale_importlib
import network_language_names as _language_names
import network_language as _network_language
from hashlib import sha256 as _locale_sha256
from pathlib import Path as _LocalePath

# Refresh the cached language modules once per source revision, not just when a
# particular language was first introduced. Streamlit reruns preserve imports.
_locale_revision = tuple(
    _locale_sha256(_LocalePath(module.__file__).read_bytes()).hexdigest()
    for module in (_language_names, _network_language)
)
if getattr(_network_language, "_loaded_source_revision", None) != _locale_revision:
    _locale_importlib.invalidate_caches()
    _language_names = _locale_importlib.reload(_language_names)
    _network_language = _locale_importlib.reload(_network_language)
    _network_language._loaded_source_revision = _locale_revision

def _merge_locale_display_terms(locale, terms):
    """Prefer contextual translations without replacing a translation with English."""
    target = _network_language.TRANSLATIONS[locale]
    for key, value in terms.items():
        english = _network_language.TRANSLATIONS["en"].get(key, key)
        if locale == "en" or value not in (key, english) or target.get(key, key) in (key, english):
            target[key] = value
# Dashboard-only display vocabulary; source columns, codes and CSV exports remain unchanged.
_VACCINE_UI = {"hy":{"Vaccination coverage over time":"Պատվաստումների ընդգրկումը ժամանակի ընթացքում","Disease breakdown":"Հիվանդությունների բաշխում","All diseases":"Բոլոր հիվանդությունները","All years":"Բոլոր տարիները","All locations":"Բոլոր վայրերը","Filtered records":"Զտված գրառումներ","Reported cases":"Գրանցված դեպքեր","Countries":"Երկրներ","All records":"Բոլոր գրառումները","Diseases":"Հիվանդություններ","Cases":"Դեպքեր","Incidence rate":"Հիվանդացության ցուցանիշ","Country":"Երկիր","Country code":"Երկրի կոդ","Region":"Տարածաշրջան","No data available for these filters.":"Այս զտիչներին համապատասխան տվյալներ չկան։","No matching data.":"Համապատասխան տվյալներ չկան։","Disease cases":"Հիվանդության դեպքեր","not found":"չի գտնվել","Vaccination coverage":"Պատվաստումների ընդգրկում","Data source":"Տվյալների աղբյուր","Coverage category":"Ընդգրկման կատեգորիա"},"he":{"Vaccination coverage over time":"כיסוי חיסונים לאורך זמן","Disease breakdown":"התפלגות מחלות","All diseases":"כל המחלות","All years":"כל השנים","All locations":"כל המיקומים","Filtered records":"רשומות מסוננות","Reported cases":"מקרים מדווחים","Countries":"מדינות","All records":"כל הרשומות","Diseases":"מחלות","Cases":"מקרים","Incidence rate":"שיעור היארעות","Country":"מדינה","Country code":"קוד מדינה","Region":"אזור","No data available for these filters.":"אין נתונים זמינים עבור מסננים אלה.","No matching data.":"אין נתונים תואמים.","Disease cases":"מקרי מחלה","not found":"לא נמצא","Vaccination coverage":"כיסוי חיסונים","Data source":"מקור נתונים","Coverage category":"קטגוריית כיסוי"},"ar":{"Vaccination coverage over time":"التغطية بالتطعيم عبر الزمن","Disease breakdown":"توزيع الأمراض","All diseases":"جميع الأمراض","All years":"جميع السنوات","All locations":"جميع المواقع","Filtered records":"السجلات المصفاة","Reported cases":"الحالات المبلغ عنها","Countries":"البلدان","All records":"جميع السجلات","Diseases":"الأمراض","Cases":"الحالات","Incidence rate":"معدل الحدوث","Country":"البلد","Country code":"رمز البلد","Region":"المنطقة","No data available for these filters.":"لا تتوفر بيانات لهذه المرشحات.","No matching data.":"لا توجد بيانات مطابقة.","Disease cases":"حالات المرض","not found":"غير موجود","Vaccination coverage":"التغطية بالتطعيم","Data source":"مصدر البيانات","Coverage category":"فئة التغطية","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"اسحب لتدوير الكرة الأرضية، ومرّر أو حرّك إصبعين للتكبير والتصغير. تعني المرشحات الفارغة عرض جميع القيم."},"es":{"Vaccination coverage over time":"Cobertura de vacunación a lo largo del tiempo","Disease breakdown":"Distribución de enfermedades","All diseases":"Todas las enfermedades","All years":"Todos los años","All locations":"Todas las ubicaciones","Filtered records":"Registros filtrados","Reported cases":"Casos notificados","Countries":"Países","All records":"Todos los registros","Diseases":"Enfermedades","Cases":"Casos","Incidence rate":"Tasa de incidencia","Country":"País","Country code":"Código de país","Region":"Región","No data available for these filters.":"No hay datos disponibles para estos filtros.","No matching data.":"No hay datos coincidentes.","Disease cases":"Casos de enfermedad","not found":"no encontrado","Vaccination coverage":"Cobertura de vacunación","Data source":"Fuente de datos","Coverage category":"Categoría de cobertura","Interactive world view · disease surveillance · vaccination coverage":"Vista interactiva del mundo · vigilancia de enfermedades · cobertura de vacunación","🌐 Global Disease Cases Map":"🌐 Mapa mundial de casos de enfermedades","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"Arrastra para girar el globo; desplaza la rueda o pellizca para acercar o alejar. Los filtros vacíos incluyen todos los valores.","Compare vaccination coverage between countries":"Comparar la cobertura de vacunación entre países","First country":"Primer país","Second country":"Segundo país","Vaccine to compare":"Vacuna que se comparará","Compare regions":"Comparar regiones","Latest vaccination coverage comparison":"Comparación de la cobertura de vacunación más reciente","Vaccination coverage dataset":"Conjunto de datos de cobertura de vacunación","Reported disease cases over time":"Casos de enfermedades notificados a lo largo del tiempo","Selected country diseases over time":"Enfermedades del país seleccionado a lo largo del tiempo","Disease incidence rate over time":"Tasa de incidencia de enfermedades a lo largo del tiempo","📊 Dataset overview, filtered records and data preview":"📊 Resumen del conjunto de datos, registros filtrados y vista previa","Download filtered records (CSV)":"Descargar registros filtrados (CSV)","ℹ️ Data sources and interpretation":"ℹ️ Fuentes de datos e interpretación"},"fr":{"Vaccination coverage over time":"Couverture vaccinale au fil du temps","Disease breakdown":"Répartition des maladies","All diseases":"Toutes les maladies","All years":"Toutes les années","All locations":"Tous les lieux","Filtered records":"Enregistrements filtrés","Reported cases":"Cas signalés","Countries":"Pays","All records":"Tous les enregistrements","Diseases":"Maladies","Cases":"Cas","Incidence rate":"Taux d’incidence","Country":"Pays","Country code":"Code pays","Region":"Région","No data available for these filters.":"Aucune donnée disponible pour ces filtres.","No matching data.":"Aucune donnée correspondante.","Disease cases":"Cas de maladie","not found":"introuvable","Vaccination coverage":"Couverture vaccinale","Data source":"Source des données","Coverage category":"Catégorie de couverture","Interactive world view · disease surveillance · vaccination coverage":"Vue interactive du monde · surveillance des maladies · couverture vaccinale","🌐 Global Disease Cases Map":"🌐 Carte mondiale des cas de maladie","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"Faites glisser pour faire tourner le globe ; utilisez la molette ou pincez pour zoomer. Les filtres vides incluent toutes les valeurs.","Compare vaccination coverage between countries":"Comparer la couverture vaccinale entre pays","First country":"Premier pays","Second country":"Deuxième pays","Vaccine to compare":"Vaccin à comparer","Compare regions":"Comparer les régions","Latest vaccination coverage comparison":"Comparaison de la couverture vaccinale la plus récente","Vaccination coverage dataset":"Jeu de données sur la couverture vaccinale","Reported disease cases over time":"Cas de maladie signalés au fil du temps","Selected country diseases over time":"Maladies du pays sélectionné au fil du temps","Disease incidence rate over time":"Taux d’incidence des maladies au fil du temps","📊 Dataset overview, filtered records and data preview":"📊 Vue d’ensemble du jeu de données, enregistrements filtrés et aperçu","Download filtered records (CSV)":"Télécharger les enregistrements filtrés (CSV)","ℹ️ Data sources and interpretation":"ℹ️ Sources des données et interprétation","💉 Vaccination":"💉 Vaccination et immunisation"},"de":{"Vaccination coverage over time":"Impfquote im Zeitverlauf","Disease breakdown":"Verteilung der Krankheiten","All diseases":"Alle Krankheiten","All years":"Alle Jahre","All locations":"Alle Orte","Filtered records":"Gefilterte Datensätze","Reported cases":"Gemeldete Fälle","Countries":"Länder","All records":"Alle Datensätze","Diseases":"Krankheiten","Cases":"Fälle","Incidence rate":"Inzidenzrate","Country":"Land","Country code":"Ländercode","Region":"Region","No data available for these filters.":"Für diese Filter sind keine Daten verfügbar.","No matching data.":"Keine passenden Daten.","Disease cases":"Krankheitsfälle","not found":"nicht gefunden","Vaccination coverage":"Impfquote","Data source":"Datenquelle","Coverage category":"Kategorie der Impfquote","Interactive world view · disease surveillance · vaccination coverage":"Interaktive Weltansicht · Krankheitsüberwachung · Impfquote","🌐 Global Disease Cases Map":"🌐 Weltkarte der Krankheitsfälle","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"Ziehen Sie zum Drehen des Globus; scrollen oder mit zwei Fingern zoomen. Leere Filter berücksichtigen alle Werte.","Compare vaccination coverage between countries":"Impfquoten zwischen Ländern vergleichen","First country":"Erstes Land","Second country":"Zweites Land","Vaccine to compare":"Zu vergleichender Impfstoff","Compare regions":"Regionen vergleichen","Latest vaccination coverage comparison":"Vergleich der aktuellsten Impfquoten","Vaccination coverage dataset":"Datensatz zur Impfquote","Reported disease cases over time":"Gemeldete Krankheitsfälle im Zeitverlauf","Selected country diseases over time":"Krankheiten im ausgewählten Land im Zeitverlauf","Disease incidence rate over time":"Krankheitsinzidenz im Zeitverlauf","📊 Dataset overview, filtered records and data preview":"📊 Datensatzübersicht, gefilterte Datensätze und Datenvorschau","Download filtered records (CSV)":"Gefilterte Datensätze herunterladen (CSV)","ℹ️ Data sources and interpretation":"ℹ️ Datenquellen und Interpretation"},"pt":{"Vaccination coverage over time":"Cobertura vacinal ao longo do tempo","Disease breakdown":"Distribuição de doenças","All diseases":"Todas as doenças","All years":"Todos os anos","All locations":"Todos os locais","Filtered records":"Registros filtrados","Reported cases":"Casos notificados","Countries":"Países","All records":"Todos os registros","Diseases":"Doenças","Cases":"Casos","Incidence rate":"Taxa de incidência","Country":"País","Country code":"Código do país","Region":"Região","No data available for these filters.":"Não há dados disponíveis para estes filtros.","No matching data.":"Não há dados correspondentes.","Disease cases":"Casos da doença","not found":"não encontrado","Vaccination coverage":"Cobertura vacinal","Data source":"Fonte de dados","Coverage category":"Categoria de cobertura","Interactive world view · disease surveillance · vaccination coverage":"Visão interativa do mundo · vigilância de doenças · cobertura vacinal","🌐 Global Disease Cases Map":"🌐 Mapa mundial de casos de doenças","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"Arraste para girar o globo; use a roda do mouse ou o gesto de pinça para ampliar ou reduzir. Filtros vazios incluem todos os valores.","Compare vaccination coverage between countries":"Comparar a cobertura vacinal entre países","First country":"Primeiro país","Second country":"Segundo país","Vaccine to compare":"Vacina a comparar","Compare regions":"Comparar regiões","Latest vaccination coverage comparison":"Comparação da cobertura vacinal mais recente","Vaccination coverage dataset":"Conjunto de dados de cobertura vacinal","Reported disease cases over time":"Casos de doenças notificados ao longo do tempo","Selected country diseases over time":"Doenças do país selecionado ao longo do tempo","Disease incidence rate over time":"Taxa de incidência de doenças ao longo do tempo","📊 Dataset overview, filtered records and data preview":"📊 Visão geral do conjunto de dados, registros filtrados e prévia","Download filtered records (CSV)":"Baixar registros filtrados (CSV)","ℹ️ Data sources and interpretation":"ℹ️ Fontes de dados e interpretação"},"ru":{"Vaccination coverage over time":"Охват вакцинацией с течением времени","Disease breakdown":"Распределение по заболеваниям","All diseases":"Все заболевания","All years":"Все годы","All locations":"Все местоположения","Filtered records":"Отфильтрованные записи","Reported cases":"Зарегистрированные случаи","Countries":"Страны","All records":"Все записи","Diseases":"Заболевания","Cases":"Случаи","Incidence rate":"Показатель заболеваемости","Country":"Страна","Country code":"Код страны","Region":"Регион","No data available for these filters.":"Для этих фильтров нет данных.","No matching data.":"Нет соответствующих данных.","Disease cases":"Случаи заболевания","not found":"не найдено","Vaccination coverage":"Охват вакцинацией","Data source":"Источник данных","Coverage category":"Категория охвата","🌍 Global Vaccination & Disease Dashboard":"🌍 Глобальная панель вакцинации и заболеваний","Interactive world view · disease surveillance · vaccination coverage":"Интерактивная карта мира · эпидемиологический надзор · охват вакцинацией","Disease":"Заболевание","Year":"Год","Location":"Местоположение","🌐 Global Disease Cases Map":"🌐 Мировая карта случаев заболеваний","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"Перетаскивайте, чтобы вращать глобус; прокручивайте или сводите пальцы для изменения масштаба. Пустые фильтры включают все значения.","💉 Vaccination":"💉 Вакцинация","Vaccine":"Вакцина","Compare vaccination coverage between countries":"Сравнить охват вакцинацией по странам","First country":"Первая страна","Second country":"Вторая страна","Vaccine to compare":"Вакцина для сравнения","Compare regions":"Сравнить регионы","Latest vaccination coverage comparison":"Сравнение последних показателей охвата вакцинацией","Vaccination coverage dataset":"Набор данных об охвате вакцинацией","🦠 Disease":"🦠 Заболевания","Reported disease cases over time":"Зарегистрированные случаи заболеваний с течением времени","Selected country diseases over time":"Заболевания в выбранной стране с течением времени","Disease incidence rate over time":"Динамика показателей заболеваемости","📊 Dataset overview, filtered records and data preview":"📊 Обзор набора данных, отфильтрованные записи и предварительный просмотр","Download filtered records (CSV)":"Скачать отфильтрованные записи (CSV)","ℹ️ Data sources and interpretation":"ℹ️ Источники данных и интерпретация"},"ja":{"Vaccination coverage over time":"予防接種率の推移","Disease breakdown":"疾病別の内訳","All diseases":"すべての疾病","All years":"すべての年","All locations":"すべての地域","Filtered records":"絞り込み後の記録","Reported cases":"報告された症例","Countries":"国","All records":"すべての記録","Diseases":"疾病","Cases":"症例数","Incidence rate":"罹患率","Country":"国","Country code":"国コード","Region":"地域","No data available for these filters.":"この条件に該当するデータはありません。","No matching data.":"一致するデータがありません。","Disease cases":"疾病の症例","not found":"見つかりません","Vaccination coverage":"予防接種率","Data source":"データソース","Coverage category":"接種率の分類","Interactive world view · disease surveillance · vaccination coverage":"インタラクティブな世界地図 · 疾病監視 · 予防接種率","🌐 Global Disease Cases Map":"🌐 世界の疾病症例マップ","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"ドラッグして地球儀を回転させ、スクロールまたはピンチ操作で拡大・縮小します。フィルターを空欄にするとすべての値が表示されます。","Compare vaccination coverage between countries":"国別の予防接種率を比較","First country":"1か国目","Second country":"2か国目","Vaccine to compare":"比較するワクチン","Compare regions":"地域別に比較","Latest vaccination coverage comparison":"最新の予防接種率の比較","Vaccination coverage dataset":"予防接種率データセット","Reported disease cases over time":"報告された疾病症例数の推移","Selected country diseases over time":"選択した国の疾病の推移","Disease incidence rate over time":"疾病罹患率の推移","📊 Dataset overview, filtered records and data preview":"📊 データセットの概要、絞り込み結果、データのプレビュー","Download filtered records (CSV)":"絞り込んだ記録をダウンロード（CSV）","ℹ️ Data sources and interpretation":"ℹ️ データの出典と解釈"},"zh":{"Vaccination coverage over time":"疫苗接种覆盖率随时间变化","Disease breakdown":"疾病分布","All diseases":"所有疾病","All years":"所有年份","All locations":"所有地点","Filtered records":"筛选后的记录","Reported cases":"报告病例","Countries":"国家","All records":"所有记录","Diseases":"疾病","Cases":"病例数","Incidence rate":"发病率","Country":"国家","Country code":"国家代码","Region":"地区","No data available for these filters.":"没有符合这些筛选条件的数据。","No matching data.":"没有匹配的数据。","Disease cases":"疾病病例","not found":"未找到","Vaccination coverage":"疫苗接种覆盖率","Data source":"数据来源","Coverage category":"覆盖率类别","Interactive world view · disease surveillance · vaccination coverage":"交互式全球视图 · 疾病监测 · 疫苗接种覆盖率","🌐 Global Disease Cases Map":"🌐 全球疾病病例地图","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"拖动以旋转地球仪；滚动或双指捏合以缩放。筛选条件留空表示包含所有值。","Compare vaccination coverage between countries":"比较各国疫苗接种覆盖率","First country":"第一个国家","Second country":"第二个国家","Vaccine to compare":"要比较的疫苗","Compare regions":"比较各地区","Latest vaccination coverage comparison":"最新疫苗接种覆盖率比较","Vaccination coverage dataset":"疫苗接种覆盖率数据集","Reported disease cases over time":"报告疾病病例数随时间变化","Selected country diseases over time":"所选国家的疾病随时间变化","Disease incidence rate over time":"疾病发病率随时间变化","📊 Dataset overview, filtered records and data preview":"📊 数据集概览、筛选后的记录与数据预览","Download filtered records (CSV)":"下载筛选后的记录（CSV）","ℹ️ Data sources and interpretation":"ℹ️ 数据来源与解读"},"zh-Hant":{"Vaccination coverage over time":"疫苗接種涵蓋率隨時間變化","Disease breakdown":"疾病分布","All diseases":"所有疾病","All years":"所有年份","All locations":"所有地點","Filtered records":"篩選後的紀錄","Reported cases":"通報病例","Countries":"國家","All records":"所有紀錄","Diseases":"疾病","Cases":"病例數","Incidence rate":"發生率","Country":"國家","Country code":"國家代碼","Region":"地區","No data available for these filters.":"沒有符合這些篩選條件的資料。","No matching data.":"沒有相符的資料。","Disease cases":"疾病病例","not found":"找不到","Vaccination coverage":"疫苗接種涵蓋率","Data source":"資料來源","Coverage category":"涵蓋率類別","🌍 Global Vaccination & Disease Dashboard":"🌍 全球疫苗接種與疾病儀表板","Interactive world view · disease surveillance · vaccination coverage":"互動式全球檢視 · 疾病監測 · 疫苗接種涵蓋率","Disease":"疾病","Year":"年份","Location":"地點","🌐 Global Disease Cases Map":"🌐 全球疾病病例地圖","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"拖曳以旋轉地球儀；捲動或以雙指縮放。篩選條件留空代表包含所有值。","💉 Vaccination":"💉 疫苗接種","Vaccine":"疫苗","Compare vaccination coverage between countries":"比較各國疫苗接種涵蓋率","First country":"第一個國家","Second country":"第二個國家","Vaccine to compare":"欲比較的疫苗","Compare regions":"比較各地區","Latest vaccination coverage comparison":"最新疫苗接種涵蓋率比較","Vaccination coverage dataset":"疫苗接種涵蓋率資料集","🦠 Disease":"🦠 疾病","Reported disease cases over time":"通報疾病病例數隨時間變化","Selected country diseases over time":"所選國家的疾病隨時間變化","Disease incidence rate over time":"疾病發生率隨時間變化","📊 Dataset overview, filtered records and data preview":"📊 資料集總覽、篩選後的紀錄與資料預覽","Download filtered records (CSV)":"下載篩選後的紀錄（CSV）","ℹ️ Data sources and interpretation":"ℹ️ 資料來源與解讀"},"ko":{"Vaccination coverage over time":"시간에 따른 예방접종률","Disease breakdown":"질병별 분포","All diseases":"모든 질병","All years":"모든 연도","All locations":"모든 지역","Filtered records":"필터링된 기록","Reported cases":"보고된 사례","Countries":"국가","All records":"전체 기록","Diseases":"질병","Cases":"사례 수","Incidence rate":"발생률","Country":"국가","Country code":"국가 코드","Region":"지역","No data available for these filters.":"이 필터에 해당하는 데이터가 없습니다.","No matching data.":"일치하는 데이터가 없습니다.","Disease cases":"질병 사례","not found":"찾을 수 없음","Vaccination coverage":"예방접종률","Data source":"데이터 출처","Coverage category":"접종률 범주","🌍 Global Vaccination & Disease Dashboard":"🌍 세계 예방접종 및 질병 대시보드","Interactive world view · disease surveillance · vaccination coverage":"대화형 세계 지도 · 질병 감시 · 예방접종률","Disease":"질병","Year":"연도","Location":"지역","🌐 Global Disease Cases Map":"🌐 세계 질병 사례 지도","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"드래그하여 지구본을 회전하고 스크롤하거나 손가락을 오므려 확대·축소하세요. 필터를 비워 두면 모든 값이 표시됩니다.","💉 Vaccination":"💉 예방접종","Vaccine":"백신","Compare vaccination coverage between countries":"국가 간 예방접종률 비교","First country":"첫 번째 국가","Second country":"두 번째 국가","Vaccine to compare":"비교할 백신","Compare regions":"지역 비교","Latest vaccination coverage comparison":"최신 예방접종률 비교","Vaccination coverage dataset":"예방접종률 데이터 세트","🦠 Disease":"🦠 질병","Reported disease cases over time":"시간에 따른 보고된 질병 사례","Selected country diseases over time":"시간에 따른 선택 국가의 질병","Disease incidence rate over time":"시간에 따른 질병 발생률","📊 Dataset overview, filtered records and data preview":"📊 데이터 세트 개요, 필터링된 기록 및 데이터 미리보기","Download filtered records (CSV)":"필터링된 기록 다운로드(CSV)","ℹ️ Data sources and interpretation":"ℹ️ 데이터 출처 및 해석"},"it":{"Vaccination coverage over time":"Copertura vaccinale nel tempo","Disease breakdown":"Distribuzione delle malattie","All diseases":"Tutte le malattie","All years":"Tutti gli anni","All locations":"Tutti i luoghi","Filtered records":"Record filtrati","Reported cases":"Casi segnalati","Countries":"Paesi","All records":"Tutti i record","Diseases":"Malattie","Cases":"Casi","Incidence rate":"Tasso di incidenza","Country":"Paese","Country code":"Codice paese","Region":"Regione","No data available for these filters.":"Nessun dato disponibile per questi filtri.","No matching data.":"Nessun dato corrispondente.","Disease cases":"Casi di malattia","not found":"non trovato","Vaccination coverage":"Copertura vaccinale","Data source":"Fonte dei dati","Coverage category":"Categoria di copertura","🌍 Global Vaccination & Disease Dashboard":"🌍 Dashboard globale su vaccinazioni e malattie","Interactive world view · disease surveillance · vaccination coverage":"Vista interattiva del mondo · sorveglianza delle malattie · copertura vaccinale","Disease":"Malattia","Year":"Anno","Location":"Località","🌐 Global Disease Cases Map":"🌐 Mappa globale dei casi di malattia","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"Trascina per ruotare il globo; scorri o pizzica per ingrandire o ridurre. I filtri vuoti includono tutti i valori.","💉 Vaccination":"💉 Vaccinazioni","Vaccine":"Vaccino","Compare vaccination coverage between countries":"Confronta la copertura vaccinale tra Paesi","First country":"Primo Paese","Second country":"Secondo Paese","Vaccine to compare":"Vaccino da confrontare","Compare regions":"Confronta le regioni","Latest vaccination coverage comparison":"Confronto della copertura vaccinale più recente","Vaccination coverage dataset":"Set di dati sulla copertura vaccinale","🦠 Disease":"🦠 Malattie","Reported disease cases over time":"Casi di malattia segnalati nel tempo","Selected country diseases over time":"Malattie del Paese selezionato nel tempo","Disease incidence rate over time":"Tasso di incidenza delle malattie nel tempo","📊 Dataset overview, filtered records and data preview":"📊 Panoramica del set di dati, record filtrati e anteprima","Download filtered records (CSV)":"Scarica i record filtrati (CSV)","ℹ️ Data sources and interpretation":"ℹ️ Fonti dei dati e interpretazione"},"hi":{"Vaccination coverage over time":"समय के साथ टीकाकरण कवरेज","Disease breakdown":"रोगों का वितरण","All diseases":"सभी रोग","All years":"सभी वर्ष","All locations":"सभी स्थान","Filtered records":"फ़िल्टर किए गए रिकॉर्ड","Reported cases":"रिपोर्ट किए गए मामले","Countries":"देश","All records":"सभी रिकॉर्ड","Diseases":"रोग","Cases":"मामले","Incidence rate":"रोग घटना दर","Country":"देश","Country code":"देश का कोड","Region":"क्षेत्र","No data available for these filters.":"इन फ़िल्टरों के लिए कोई डेटा उपलब्ध नहीं है।","No matching data.":"कोई मेल खाता डेटा नहीं है।","Disease cases":"रोग के मामले","not found":"नहीं मिला","Vaccination coverage":"टीकाकरण कवरेज","Data source":"डेटा स्रोत","Coverage category":"कवरेज श्रेणी","Interactive world view · disease surveillance · vaccination coverage":"संवादात्मक विश्व दृश्य · रोग निगरानी · टीकाकरण कवरेज","🌐 Global Disease Cases Map":"🌐 विश्व रोग मामलों का मानचित्र","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"ग्लोब घुमाने के लिए खींचें; ज़ूम करने के लिए स्क्रॉल करें या दो उँगलियों से पिंच करें। फ़िल्टर खाली छोड़ने पर सभी मान दिखते हैं।","Compare vaccination coverage between countries":"देशों के बीच टीकाकरण कवरेज की तुलना करें","First country":"पहला देश","Second country":"दूसरा देश","Vaccine to compare":"तुलना के लिए टीका","Compare regions":"क्षेत्रों की तुलना करें","Latest vaccination coverage comparison":"नवीनतम टीकाकरण कवरेज की तुलना","Vaccination coverage dataset":"टीकाकरण कवरेज का डेटासेट","Reported disease cases over time":"समय के साथ रिपोर्ट किए गए रोग के मामले","Selected country diseases over time":"समय के साथ चुने गए देश के रोग","Disease incidence rate over time":"समय के साथ रोग की घटना दर","📊 Dataset overview, filtered records and data preview":"📊 डेटासेट का अवलोकन, फ़िल्टर किए गए रिकॉर्ड और डेटा का पूर्वावलोकन","Download filtered records (CSV)":"फ़िल्टर किए गए रिकॉर्ड डाउनलोड करें (CSV)","ℹ️ Data sources and interpretation":"ℹ️ डेटा स्रोत और व्याख्या"},"fa":{"Vaccination coverage over time":"پوشش واکسیناسیون در طول زمان","Disease breakdown":"توزیع بیماری‌ها","All diseases":"همه بیماری‌ها","All years":"همه سال‌ها","All locations":"همه مکان‌ها","Filtered records":"رکوردهای پالایش‌شده","Reported cases":"موارد گزارش‌شده","Countries":"کشورها","All records":"همه رکوردها","Diseases":"بیماری‌ها","Cases":"موارد","Incidence rate":"نرخ بروز","Country":"کشور","Country code":"کد کشور","Region":"منطقه","No data available for these filters.":"هیچ داده‌ای برای این فیلترها موجود نیست.","No matching data.":"داده منطبقی وجود ندارد.","Disease cases":"موارد بیماری","not found":"یافت نشد","Vaccination coverage":"پوشش واکسیناسیون","Data source":"منبع داده","Coverage category":"دسته‌بندی پوشش","🌍 Global Vaccination & Disease Dashboard":"🌍 داشبورد جهانی واکسیناسیون و بیماری‌ها","Interactive world view · disease surveillance · vaccination coverage":"نمای تعاملی جهان · پایش بیماری‌ها · پوشش واکسیناسیون","Disease":"بیماری","Year":"سال","Location":"مکان","🌐 Global Disease Cases Map":"🌐 نقشه جهانی موارد بیماری","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"برای چرخاندن کره آن را بکشید؛ برای تغییر بزرگ‌نمایی پیمایش کنید یا دو انگشت را باز و بسته کنید. فیلترهای خالی همه مقادیر را شامل می‌شوند.","💉 Vaccination":"💉 واکسیناسیون","Vaccine":"واکسن","Compare vaccination coverage between countries":"مقایسه پوشش واکسیناسیون میان کشورها","First country":"کشور اول","Second country":"کشور دوم","Vaccine to compare":"واکسن مورد مقایسه","Compare regions":"مقایسه مناطق","Latest vaccination coverage comparison":"مقایسه تازه‌ترین پوشش واکسیناسیون","Vaccination coverage dataset":"مجموعه داده‌های پوشش واکسیناسیون","🦠 Disease":"🦠 بیماری‌ها","Reported disease cases over time":"موارد گزارش‌شده بیماری‌ها در طول زمان","Selected country diseases over time":"بیماری‌های کشور انتخاب‌شده در طول زمان","Disease incidence rate over time":"نرخ بروز بیماری در طول زمان","📊 Dataset overview, filtered records and data preview":"📊 نمای کلی مجموعه داده، رکوردهای پالایش‌شده و پیش‌نمایش داده‌ها","Download filtered records (CSV)":"بارگیری رکوردهای پالایش‌شده (CSV)","ℹ️ Data sources and interpretation":"ℹ️ منابع داده و تفسیر"},"en":{"Vaccination coverage over time":"Vaccination coverage over time","Disease breakdown":"Disease breakdown","All diseases":"All diseases","All years":"All years","All locations":"All locations","Filtered records":"Filtered records","Reported cases":"Reported cases","Countries":"Countries","All records":"All records","Diseases":"Diseases","Cases":"Cases","Incidence rate":"Incidence rate","Country":"Country","Country code":"Country code","Region":"Region","No data available for these filters.":"No data available for these filters.","No matching data.":"No matching data.","Disease cases":"Disease cases","not found":"not found","Vaccination coverage":"Vaccination coverage","Data source":"Data source","Coverage category":"Coverage category"},"vi":{"🌍 Global Vaccination & Disease Dashboard":"🌍 Bảng điều khiển tiêm chủng và bệnh tật toàn cầu","Interactive world view · disease surveillance · vaccination coverage":"Bản đồ thế giới tương tác · giám sát dịch bệnh · độ bao phủ tiêm chủng","Disease":"Bệnh","All diseases":"Tất cả bệnh","Year":"Năm","All years":"Tất cả các năm","Location":"Địa điểm","All locations":"Tất cả địa điểm","🌐 Global Disease Cases Map":"🌐 Bản đồ ca bệnh toàn cầu","Cases":"Ca bệnh","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"Kéo để xoay quả địa cầu; cuộn hoặc chụm ngón tay để thu phóng. Để trống bộ lọc để hiển thị mọi giá trị.","Filtered records":"Bản ghi đã lọc","Reported cases":"Ca bệnh được báo cáo","Countries":"Quốc gia","💉 Vaccination":"💉 Tiêm chủng","Vaccination coverage over time":"Độ bao phủ tiêm chủng theo thời gian","Vaccine":"Vắc-xin","Compare vaccination coverage between countries":"So sánh độ bao phủ tiêm chủng giữa các quốc gia","First country":"Quốc gia thứ nhất","Second country":"Quốc gia thứ hai","Vaccine to compare":"Vắc-xin cần so sánh","Compare regions":"So sánh các khu vực","Regions":"Khu vực","Latest vaccination coverage comparison":"So sánh độ bao phủ tiêm chủng mới nhất","Vaccination coverage dataset":"Bộ dữ liệu độ bao phủ tiêm chủng","🦠 Disease":"🦠 Bệnh","Disease breakdown":"Phân bố theo bệnh","Reported disease cases over time":"Ca bệnh được báo cáo theo thời gian","Selected country diseases over time":"Các bệnh tại quốc gia đã chọn theo thời gian","Disease incidence rate over time":"Tỷ lệ mắc bệnh theo thời gian","📊 Dataset overview, filtered records and data preview":"📊 Tổng quan bộ dữ liệu, bản ghi đã lọc và xem trước dữ liệu","All records":"Tất cả bản ghi","Diseases":"Các bệnh","Download filtered records (CSV)":"Tải xuống bản ghi đã lọc (CSV)","ℹ️ Data sources and interpretation":"ℹ️ Nguồn dữ liệu và cách diễn giải","Disease cases":"Ca bệnh","Vaccination coverage":"Độ bao phủ tiêm chủng","Incidence rate":"Tỷ lệ mắc bệnh"},"th":{"🌍 Global Vaccination & Disease Dashboard":"🌍 แดชบอร์ดการฉีดวัคซีนและโรคทั่วโลก","Interactive world view · disease surveillance · vaccination coverage":"มุมมองโลกแบบโต้ตอบ · การเฝ้าระวังโรค · ความครอบคลุมของการฉีดวัคซีน","All diseases":"ทุกโรค","All years":"ทุกปี","All locations":"ทุกสถานที่","🌐 Global Disease Cases Map":"🌐 แผนที่จำนวนผู้ป่วยทั่วโลก","Cases":"จำนวนผู้ป่วย","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"ลากเพื่อหมุนลูกโลก เลื่อนหรือจีบนิ้วเพื่อซูม เว้นตัวกรองว่างเพื่อแสดงค่าทั้งหมด","Filtered records":"รายการที่กรองแล้ว","Reported cases":"จำนวนผู้ป่วยที่รายงาน","Countries":"ประเทศ","💉 Vaccination":"💉 การฉีดวัคซีน","Vaccination coverage over time":"ความครอบคลุมของการฉีดวัคซีนตามเวลา","Compare vaccination coverage between countries":"เปรียบเทียบความครอบคลุมของการฉีดวัคซีนระหว่างประเทศ","First country":"ประเทศแรก","Second country":"ประเทศที่สอง","Vaccine to compare":"วัคซีนที่ต้องการเปรียบเทียบ","Compare regions":"เปรียบเทียบภูมิภาค","Latest vaccination coverage comparison":"การเปรียบเทียบความครอบคลุมของการฉีดวัคซีนล่าสุด","Vaccination coverage dataset":"ชุดข้อมูลความครอบคลุมของการฉีดวัคซีน","🦠 Disease":"🦠 โรค","Disease breakdown":"การจำแนกตามโรค","Reported disease cases over time":"จำนวนผู้ป่วยที่รายงานตามเวลา","Selected country diseases over time":"โรคในประเทศที่เลือกตามเวลา","Disease incidence rate over time":"อัตราอุบัติการณ์ของโรคตามเวลา","📊 Dataset overview, filtered records and data preview":"📊 ภาพรวมชุดข้อมูล รายการที่กรองแล้ว และตัวอย่างข้อมูล","All records":"รายการทั้งหมด","Diseases":"โรคต่าง ๆ","Download filtered records (CSV)":"ดาวน์โหลดรายการที่กรองแล้ว (CSV)","ℹ️ Data sources and interpretation":"ℹ️ แหล่งข้อมูลและการตีความ","Disease cases":"จำนวนผู้ป่วย","Vaccination coverage":"ความครอบคลุมของการฉีดวัคซีน","Incidence rate":"อัตราอุบัติการณ์"},"nb":{"🌍 Global Vaccination & Disease Dashboard":"🌍 Global oversikt over vaksinasjon og sykdom","Interactive world view · disease surveillance · vaccination coverage":"Interaktivt verdenskart · sykdomsovervåking · vaksinasjonsdekning","Disease":"Sykdom","All diseases":"Alle sykdommer","Year":"År","All years":"Alle år","Location":"Sted","All locations":"Alle steder","🌐 Global Disease Cases Map":"🌐 Verdenskart over sykdomstilfeller","Cases":"Tilfeller","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"Dra for å rotere globusen; rull eller bruk to fingre for å zoome. Tomme filtre viser alle verdier.","Filtered records":"Filtrerte poster","Reported cases":"Rapporterte tilfeller","Countries":"Land","💉 Vaccination":"💉 Vaksinasjon","Vaccination coverage over time":"Vaksinasjonsdekning over tid","Vaccine":"Vaksine","Compare vaccination coverage between countries":"Sammenlign vaksinasjonsdekning mellom land","First country":"Første land","Second country":"Andre land","Vaccine to compare":"Vaksine som skal sammenlignes","Compare regions":"Sammenlign regioner","Regions":"Regioner","Latest vaccination coverage comparison":"Siste sammenligning av vaksinasjonsdekning","Vaccination coverage dataset":"Datasett for vaksinasjonsdekning","🦠 Disease":"🦠 Sykdom","Disease breakdown":"Fordeling etter sykdom","Reported disease cases over time":"Rapporterte sykdomstilfeller over tid","Selected country diseases over time":"Sykdommer i valgt land over tid","Disease incidence rate over time":"Sykdomsinsidens over tid","📊 Dataset overview, filtered records and data preview":"📊 Datasettoversikt, filtrerte poster og forhåndsvisning","All records":"Alle poster","Diseases":"Sykdommer","Download filtered records (CSV)":"Last ned filtrerte poster (CSV)","ℹ️ Data sources and interpretation":"ℹ️ Datakilder og tolkning","Disease cases":"Sykdomstilfeller","Vaccination coverage":"Vaksinasjonsdekning","Incidence rate":"Insidensrate"},"lt":{"🌍 Global Vaccination & Disease Dashboard":"🌍 Pasaulinė skiepijimo ir ligų suvestinė","Interactive world view · disease surveillance · vaccination coverage":"Interaktyvus pasaulio žemėlapis · ligų stebėsena · skiepijimo aprėptis","Disease":"Liga","All diseases":"Visos ligos","Year":"Metai","All years":"Visi metai","Location":"Vieta","All locations":"Visos vietos","🌐 Global Disease Cases Map":"🌐 Pasaulinis ligų atvejų žemėlapis","Cases":"Atvejai","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"Vilkite, kad pasuktumėte gaublį; slinkite arba suimkite dviem pirštais, kad keistumėte mastelį. Tušti filtrai rodo visas reikšmes.","Filtered records":"Filtruoti įrašai","Reported cases":"Pranešti atvejai","Countries":"Šalys","💉 Vaccination":"💉 Skiepijimas","Vaccination coverage over time":"Skiepijimo aprėptis laikui bėgant","Vaccine":"Vakcina","Compare vaccination coverage between countries":"Palyginti skiepijimo aprėptį šalyse","First country":"Pirmoji šalis","Second country":"Antroji šalis","Vaccine to compare":"Lyginama vakcina","Compare regions":"Palyginti regionus","Regions":"Regionai","Latest vaccination coverage comparison":"Naujausias skiepijimo aprėpties palyginimas","Vaccination coverage dataset":"Skiepijimo aprėpties duomenų rinkinys","🦠 Disease":"🦠 Liga","Disease breakdown":"Pasiskirstymas pagal ligas","Reported disease cases over time":"Pranešti ligų atvejai laikui bėgant","Selected country diseases over time":"Pasirinktos šalies ligos laikui bėgant","Disease incidence rate over time":"Sergamumo rodiklis laikui bėgant","📊 Dataset overview, filtered records and data preview":"📊 Duomenų rinkinio apžvalga, filtruoti įrašai ir duomenų peržiūra","All records":"Visi įrašai","Diseases":"Ligos","Download filtered records (CSV)":"Atsisiųsti filtruotus įrašus (CSV)","ℹ️ Data sources and interpretation":"ℹ️ Duomenų šaltiniai ir aiškinimas","Disease cases":"Ligų atvejai","Vaccination coverage":"Skiepijimo aprėptis","Incidence rate":"Sergamumo rodiklis"},"be":{"🌍 Global Vaccination & Disease Dashboard":"🌍 Сусветная панэль вакцынацыі і захворванняў","Interactive world view · disease surveillance · vaccination coverage":"Інтэрактыўная карта свету · назіранне за захворваннямі · ахоп вакцынацыяй","Disease":"Захворванне","All diseases":"Усе захворванні","Year":"Год","All years":"Усе гады","Location":"Месцазнаходжанне","All locations":"Усе месцы","🌐 Global Disease Cases Map":"🌐 Сусветная карта выпадкаў захворванняў","Cases":"Выпадкі","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"Перацягвайце, каб паварочваць глобус; пракручвайце або змяняйце маштаб двума пальцамі. Пустыя фільтры паказваюць усе значэнні.","Filtered records":"Адфільтраваныя запісы","Reported cases":"Зарэгістраваныя выпадкі","Countries":"Краіны","💉 Vaccination":"💉 Вакцынацыя","Vaccination coverage over time":"Ахоп вакцынацыяй з цягам часу","Vaccine":"Вакцына","Compare vaccination coverage between countries":"Параўнаць ахоп вакцынацыяй паміж краінамі","First country":"Першая краіна","Second country":"Другая краіна","Vaccine to compare":"Вакцына для параўнання","Compare regions":"Параўнаць рэгіёны","Regions":"Рэгіёны","Latest vaccination coverage comparison":"Апошняе параўнанне ахопу вакцынацыяй","Vaccination coverage dataset":"Набор даных аб ахопе вакцынацыяй","🦠 Disease":"🦠 Захворванне","Disease breakdown":"Размеркаванне па захворваннях","Reported disease cases over time":"Зарэгістраваныя выпадкі захворванняў з цягам часу","Selected country diseases over time":"Захворванні ў выбранай краіне з цягам часу","Disease incidence rate over time":"Узровень захваральнасці з цягам часу","📊 Dataset overview, filtered records and data preview":"📊 Агляд набору даных, адфільтраваныя запісы і папярэдні прагляд даных","All records":"Усе запісы","Diseases":"Захворванні","Download filtered records (CSV)":"Спампаваць адфільтраваныя запісы (CSV)","ℹ️ Data sources and interpretation":"ℹ️ Крыніцы даных і іх інтэрпрэтацыя","Disease cases":"Выпадкі захворванняў","Vaccination coverage":"Ахоп вакцынацыяй","Incidence rate":"Узровень захваральнасці"},"ka":{"🌍 Global Vaccination & Disease Dashboard":"🌍 ვაქცინაციისა და დაავადებების გლობალური პანელი","Interactive world view · disease surveillance · vaccination coverage":"ინტერაქტიული მსოფლიო რუკა · დაავადებებზე ზედამხედველობა · ვაქცინაციით მოცვა","Disease":"დაავადება","All diseases":"ყველა დაავადება","Year":"წელი","All years":"ყველა წელი","Location":"ადგილმდებარეობა","All locations":"ყველა ადგილმდებარეობა","🌐 Global Disease Cases Map":"🌐 დაავადების შემთხვევების მსოფლიო რუკა","Cases":"შემთხვევები","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"გადაათრიეთ გლობუსის მოსატრიალებლად; მასშტაბის შესაცვლელად გადაახვიეთ ან გამოიყენეთ ორი თითი. ცარიელი ფილტრები ყველა მნიშვნელობას აჩვენებს.","Filtered records":"გაფილტრული ჩანაწერები","Reported cases":"აღრიცხული შემთხვევები","Countries":"ქვეყნები","💉 Vaccination":"💉 ვაქცინაცია","Vaccination coverage over time":"ვაქცინაციით მოცვა დროთა განმავლობაში","Vaccine":"ვაქცინა","Compare vaccination coverage between countries":"შეადარეთ ვაქცინაციით მოცვა ქვეყნებს შორის","First country":"პირველი ქვეყანა","Second country":"მეორე ქვეყანა","Vaccine to compare":"შესადარებელი ვაქცინა","Compare regions":"რეგიონების შედარება","Regions":"რეგიონები","Latest vaccination coverage comparison":"ვაქცინაციით მოცვის უახლესი შედარება","Vaccination coverage dataset":"ვაქცინაციით მოცვის მონაცემთა ნაკრები","🦠 Disease":"🦠 დაავადება","Disease breakdown":"განაწილება დაავადებების მიხედვით","Reported disease cases over time":"აღრიცხული შემთხვევები დროთა განმავლობაში","Selected country diseases over time":"დაავადებები არჩეულ ქვეყანაში დროთა განმავლობაში","Disease incidence rate over time":"დაავადების ახალი შემთხვევების სიხშირე დროთა განმავლობაში","📊 Dataset overview, filtered records and data preview":"📊 მონაცემთა ნაკრების მიმოხილვა, გაფილტრული ჩანაწერები და წინასწარი ნახვა","All records":"ყველა ჩანაწერი","Diseases":"დაავადებები","Download filtered records (CSV)":"გაფილტრული ჩანაწერების ჩამოტვირთვა (CSV)","ℹ️ Data sources and interpretation":"ℹ️ მონაცემთა წყაროები და ინტერპრეტაცია","Disease cases":"დაავადების შემთხვევები","Vaccination coverage":"ვაქცინაციით მოცვა","Incidence rate":"ახალი შემთხვევების სიხშირე"},"mn":{"🌍 Global Vaccination & Disease Dashboard":"🌍 Дэлхийн дархлаажуулалт ба өвчний хяналтын самбар","Interactive world view · disease surveillance · vaccination coverage":"Дэлхийн интерактив зураг · өвчний тандалт · дархлаажуулалтын хамралт","Disease":"Өвчин","All diseases":"Бүх өвчин","Year":"Он","All years":"Бүх он","Location":"Байршил","All locations":"Бүх байршил","🌐 Global Disease Cases Map":"🌐 Дэлхийн өвчлөлийн тохиолдлын зураг","Cases":"Тохиолдол","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"Бөмбөрцгийг чирж эргүүлнэ; гүйлгэж эсвэл хоёр хуруугаар хэмжээг өөрчилнө. Хоосон шүүлтүүр бүх утгыг харуулна.","Filtered records":"Шүүсэн бүртгэл","Reported cases":"Бүртгэгдсэн тохиолдол","Countries":"Улс орон","💉 Vaccination":"💉 Дархлаажуулалт","Vaccination coverage over time":"Дархлаажуулалтын хамралтын хугацааны өөрчлөлт","Vaccine":"Вакцин","Compare vaccination coverage between countries":"Улс орнуудын дархлаажуулалтын хамралтыг харьцуулах","First country":"Эхний улс","Second country":"Хоёр дахь улс","Vaccine to compare":"Харьцуулах вакцин","Compare regions":"Бүс нутгийг харьцуулах","Regions":"Бүс нутаг","Latest vaccination coverage comparison":"Дархлаажуулалтын хамралтын хамгийн сүүлийн харьцуулалт","Vaccination coverage dataset":"Дархлаажуулалтын хамралтын өгөгдлийн багц","🦠 Disease":"🦠 Өвчин","Disease breakdown":"Өвчний төрлөөрх тархалт","Reported disease cases over time":"Бүртгэгдсэн өвчний тохиолдлын хугацааны өөрчлөлт","Selected country diseases over time":"Сонгосон улсын өвчний хугацааны өөрчлөлт","Disease incidence rate over time":"Өвчлөлийн түвшний хугацааны өөрчлөлт","📊 Dataset overview, filtered records and data preview":"📊 Өгөгдлийн багцын тойм, шүүсэн бүртгэл ба өгөгдлийг урьдчилан харах","All records":"Бүх бүртгэл","Diseases":"Өвчин","Download filtered records (CSV)":"Шүүсэн бүртгэлийг татаж авах (CSV)","ℹ️ Data sources and interpretation":"ℹ️ Өгөгдлийн эх сурвалж ба тайлбар","Disease cases":"Өвчний тохиолдол","Vaccination coverage":"Дархлаажуулалтын хамралт","Incidence rate":"Шинэ тохиолдлын түвшин"},"az":{"🌍 Global Vaccination & Disease Dashboard":"🌍 Qlobal vaksinasiya və xəstəliklər paneli","Interactive world view · disease surveillance · vaccination coverage":"İnteraktiv dünya xəritəsi · xəstəliklərə nəzarət · vaksinasiya əhatəsi","Disease":"Xəstəlik","All diseases":"Bütün xəstəliklər","Year":"İl","All years":"Bütün illər","Location":"Məkan","All locations":"Bütün məkanlar","🌐 Global Disease Cases Map":"🌐 Xəstəlik hallarının dünya xəritəsi","Cases":"Hallar","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"Qlobusu döndərmək üçün sürükləyin; yaxınlaşdırmaq və uzaqlaşdırmaq üçün sürüşdürün və ya iki barmaqdan istifadə edin. Boş filtrlər bütün dəyərləri göstərir.","Filtered records":"Süzgəcdən keçirilmiş qeydlər","Reported cases":"Bildirilmiş hallar","Countries":"Ölkələr","💉 Vaccination":"💉 Vaksinasiya","Vaccination coverage over time":"Zaman üzrə vaksinasiya əhatəsi","Vaccine":"Vaksin","Compare vaccination coverage between countries":"Ölkələr arasında vaksinasiya əhatəsini müqayisə edin","First country":"Birinci ölkə","Second country":"İkinci ölkə","Vaccine to compare":"Müqayisə ediləcək vaksin","Compare regions":"Regionları müqayisə edin","Regions":"Regionlar","Latest vaccination coverage comparison":"Vaksinasiya əhatəsinin ən son müqayisəsi","Vaccination coverage dataset":"Vaksinasiya əhatəsi üzrə məlumat dəsti","🦠 Disease":"🦠 Xəstəlik","Disease breakdown":"Xəstəliklər üzrə bölgü","Reported disease cases over time":"Zaman üzrə bildirilmiş xəstəlik halları","Selected country diseases over time":"Seçilmiş ölkədə zaman üzrə xəstəliklər","Disease incidence rate over time":"Zaman üzrə xəstələnmə göstəricisi","📊 Dataset overview, filtered records and data preview":"📊 Məlumat dəstinin icmalı, süzgəcdən keçirilmiş qeydlər və ilkin baxış","All records":"Bütün qeydlər","Diseases":"Xəstəliklər","Download filtered records (CSV)":"Süzgəcdən keçirilmiş qeydləri endirin (CSV)","ℹ️ Data sources and interpretation":"ℹ️ Məlumat mənbələri və şərhi","Disease cases":"Xəstəlik halları","Vaccination coverage":"Vaksinasiya əhatəsi","Incidence rate":"Xəstələnmə göstəricisi"},"tr":{"🌍 Global Vaccination & Disease Dashboard":"🌍 Küresel Aşılama ve Hastalık Panosu","Interactive world view · disease surveillance · vaccination coverage":"Etkileşimli dünya haritası · hastalık sürveyansı · aşılama kapsamı","Disease":"Hastalık","All diseases":"Tüm hastalıklar","Year":"Yıl","All years":"Tüm yıllar","Location":"Konum","All locations":"Tüm konumlar","🌐 Global Disease Cases Map":"🌐 Küresel Hastalık Vakaları Haritası","Cases":"Vakalar","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"Küreyi döndürmek için sürükleyin; yakınlaştırmak veya uzaklaştırmak için kaydırın ya da iki parmağınızı kullanın. Boş filtreler tüm değerleri gösterir.","Filtered records":"Filtrelenmiş kayıtlar","Reported cases":"Bildirilen vakalar","Countries":"Ülkeler","💉 Vaccination":"💉 Aşılama","Vaccination coverage over time":"Zaman içinde aşılama kapsamı","Vaccine":"Aşı","Compare vaccination coverage between countries":"Ülkeler arasında aşılama kapsamını karşılaştırın","First country":"Birinci ülke","Second country":"İkinci ülke","Vaccine to compare":"Karşılaştırılacak aşı","Compare regions":"Bölgeleri karşılaştırın","Regions":"Bölgeler","Latest vaccination coverage comparison":"En güncel aşılama kapsamı karşılaştırması","Vaccination coverage dataset":"Aşılama kapsamı veri kümesi","🦠 Disease":"🦠 Hastalık","Disease breakdown":"Hastalıklara göre dağılım","Reported disease cases over time":"Zaman içinde bildirilen hastalık vakaları","Selected country diseases over time":"Seçilen ülkedeki hastalıkların zaman içindeki değişimi","Disease incidence rate over time":"Zaman içinde hastalık insidansı","📊 Dataset overview, filtered records and data preview":"📊 Veri kümesi özeti, filtrelenmiş kayıtlar ve veri önizlemesi","All records":"Tüm kayıtlar","Diseases":"Hastalıklar","Download filtered records (CSV)":"Filtrelenmiş kayıtları indir (CSV)","ℹ️ Data sources and interpretation":"ℹ️ Veri kaynakları ve yorumlama","Disease cases":"Hastalık vakaları","Vaccination coverage":"Aşılama kapsamı","Incidence rate":"İnsidans hızı"},"uz":{"🌍 Global Vaccination & Disease Dashboard":"🌍 Jahon emlash va kasalliklar boshqaruv paneli","Interactive world view · disease surveillance · vaccination coverage":"Interaktiv dunyo xaritasi · kasalliklarni kuzatish · emlash qamrovi","Disease":"Kasallik","All diseases":"Barcha kasalliklar","Year":"Yil","All years":"Barcha yillar","Location":"Joylashuv","All locations":"Barcha joylashuvlar","🌐 Global Disease Cases Map":"🌐 Kasallik holatlarining jahon xaritasi","Cases":"Holatlar","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"Globusni aylantirish uchun sudrang; masshtabni oʻzgartirish uchun aylantiring yoki ikki barmoqdan foydalaning. Boʻsh filtrlar barcha qiymatlarni koʻrsatadi.","Filtered records":"Filtrlangan yozuvlar","Reported cases":"Xabar qilingan holatlar","Countries":"Mamlakatlar","💉 Vaccination":"💉 Emlash","Vaccination coverage over time":"Vaqt oʻtishi bilan emlash qamrovi","Vaccine":"Vaksina","Compare vaccination coverage between countries":"Mamlakatlar oʻrtasida emlash qamrovini taqqoslash","First country":"Birinchi mamlakat","Second country":"Ikkinchi mamlakat","Vaccine to compare":"Taqqoslanadigan vaksina","Compare regions":"Hududlarni taqqoslash","Regions":"Hududlar","Latest vaccination coverage comparison":"Emlash qamrovining eng soʻnggi taqqoslanishi","Vaccination coverage dataset":"Emlash qamrovi maʼlumotlar toʻplami","🦠 Disease":"🦠 Kasallik","Disease breakdown":"Kasalliklar boʻyicha taqsimot","Reported disease cases over time":"Vaqt oʻtishi bilan xabar qilingan kasallik holatlari","Selected country diseases over time":"Tanlangan mamlakatda vaqt oʻtishi bilan kasalliklar","Disease incidence rate over time":"Vaqt oʻtishi bilan kasallanish darajasi","📊 Dataset overview, filtered records and data preview":"📊 Maʼlumotlar toʻplami sharhi, filtrlangan yozuvlar va dastlabki koʻrinish","All records":"Barcha yozuvlar","Diseases":"Kasalliklar","Download filtered records (CSV)":"Filtrlangan yozuvlarni yuklab olish (CSV)","ℹ️ Data sources and interpretation":"ℹ️ Maʼlumot manbalari va talqini","Disease cases":"Kasallik holatlari","Vaccination coverage":"Emlash qamrovi","Incidence rate":"Kasallanish darajasi"},"kk":{"🌍 Global Vaccination & Disease Dashboard":"🌍 Дүниежүзілік вакцинация және аурулар тақтасы","Interactive world view · disease surveillance · vaccination coverage":"Интерактивті әлем картасы · ауруларды қадағалау · вакцинациямен қамту","Disease":"Ауру","All diseases":"Барлық аурулар","Year":"Жыл","All years":"Барлық жылдар","Location":"Орналасқан жер","All locations":"Барлық орындар","🌐 Global Disease Cases Map":"🌐 Дүниежүзіндегі ауру жағдайларының картасы","Cases":"Жағдайлар","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"Глобусты бұру үшін сүйреңіз; масштабтау үшін айналдырыңыз немесе екі саусақты пайдаланыңыз. Бос сүзгілер барлық мәндерді көрсетеді.","Filtered records":"Сүзілген жазбалар","Reported cases":"Хабарланған жағдайлар","Countries":"Елдер","💉 Vaccination":"💉 Вакцинация","Vaccination coverage over time":"Уақыт бойынша вакцинациямен қамту","Vaccine":"Вакцина","Compare vaccination coverage between countries":"Елдер бойынша вакцинациямен қамтуды салыстыру","First country":"Бірінші ел","Second country":"Екінші ел","Vaccine to compare":"Салыстырылатын вакцина","Compare regions":"Өңірлерді салыстыру","Regions":"Өңірлер","Latest vaccination coverage comparison":"Вакцинациямен қамтудың ең соңғы салыстыруы","Vaccination coverage dataset":"Вакцинациямен қамту деректер жинағы","🦠 Disease":"🦠 Ауру","Disease breakdown":"Аурулар бойынша бөлініс","Reported disease cases over time":"Уақыт бойынша хабарланған ауру жағдайлары","Selected country diseases over time":"Таңдалған елдегі аурулардың уақыт бойынша өзгеруі","Disease incidence rate over time":"Уақыт бойынша аурушаңдық көрсеткіші","📊 Dataset overview, filtered records and data preview":"📊 Деректер жинағына шолу, сүзілген жазбалар және деректерді алдын ала қарау","All records":"Барлық жазбалар","Diseases":"Аурулар","Download filtered records (CSV)":"Сүзілген жазбаларды жүктеп алу (CSV)","ℹ️ Data sources and interpretation":"ℹ️ Дереккөздер және түсіндіру","Disease cases":"Ауру жағдайлары","Vaccination coverage":"Вакцинациямен қамту","Incidence rate":"Аурушаңдық көрсеткіші"},"uk":{"🌍 Global Vaccination & Disease Dashboard":"🌍 Глобальна панель вакцинації та захворювань","Interactive world view · disease surveillance · vaccination coverage":"Інтерактивна карта світу · епіднагляд · охоплення вакцинацією","Disease":"Захворювання","All diseases":"Усі захворювання","Year":"Рік","All years":"Усі роки","Location":"Місце","All locations":"Усі місця","🌐 Global Disease Cases Map":"🌐 Світова карта випадків захворювань","Cases":"Випадки","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"Перетягуйте, щоб обертати глобус; прокручуйте або зводьте пальці, щоб змінити масштаб. Порожні фільтри охоплюють усі значення.","Filtered records":"Відфільтровані записи","Reported cases":"Зареєстровані випадки","Countries":"Країни","💉 Vaccination":"💉 Вакцинація","Vaccination coverage over time":"Охоплення вакцинацією в часі","Vaccine":"Вакцина","Compare vaccination coverage between countries":"Порівняти охоплення вакцинацією між країнами","First country":"Перша країна","Second country":"Друга країна","Vaccine to compare":"Вакцина для порівняння","Compare regions":"Порівняти регіони","Latest vaccination coverage comparison":"Порівняння найновіших показників охоплення вакцинацією","Vaccination coverage dataset":"Набір даних про охоплення вакцинацією","🦠 Disease":"🦠 Захворювання","Disease breakdown":"Розподіл за захворюваннями","Reported disease cases over time":"Зареєстровані випадки захворювань у часі","Selected country diseases over time":"Захворювання у вибраній країні в часі","Disease incidence rate over time":"Динаміка рівня захворюваності","📊 Dataset overview, filtered records and data preview":"📊 Огляд набору даних, відфільтровані записи та попередній перегляд","All records":"Усі записи","Diseases":"Захворювання","Download filtered records (CSV)":"Завантажити відфільтровані записи (CSV)","ℹ️ Data sources and interpretation":"ℹ️ Джерела даних та інтерпретація","Disease cases":"Випадки захворювань","Vaccination coverage":"Охоплення вакцинацією","Incidence rate":"Рівень захворюваності"},"my":{"🌍 Global Vaccination & Disease Dashboard":"🌍 ကမ္ဘာလုံးဆိုင်ရာ ကာကွယ်ဆေးထိုးနှံမှုနှင့် ရောဂါ ဒေတာပြမျက်နှာပြင်","Interactive world view · disease surveillance · vaccination coverage":"အပြန်အလှန်အသုံးပြုနိုင်သော ကမ္ဘာ့မြေပုံ · ရောဂါစောင့်ကြည့်ခြင်း · ကာကွယ်ဆေးထိုးနှံမှု လွှမ်းခြုံနှုန်း","Disease":"ရောဂါ","All diseases":"ရောဂါအားလုံး","Year":"နှစ်","All years":"နှစ်အားလုံး","Location":"တည်နေရာ","All locations":"တည်နေရာအားလုံး","🌐 Global Disease Cases Map":"🌐 ကမ္ဘာ့ရောဂါဖြစ်ပွားမှု မြေပုံ","Cases":"ဖြစ်ပွားမှုများ","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"ကမ္ဘာလုံးကို လှည့်ရန် ဆွဲပါ။ ချဲ့ရန် သို့မဟုတ် ချုံ့ရန် လှိမ့်ပါ သို့မဟုတ် လက်နှစ်ချောင်းအသုံးပြုပါ။ စစ်ထုတ်မှုများကို အလွတ်ထားလျှင် တန်ဖိုးအားလုံး ပါဝင်မည်။","Filtered records":"စစ်ထုတ်ထားသော မှတ်တမ်းများ","Reported cases":"အစီရင်ခံထားသော ဖြစ်ပွားမှုများ","Countries":"နိုင်ငံများ","💉 Vaccination":"💉 ကာကွယ်ဆေးထိုးနှံမှု","Vaccination coverage over time":"အချိန်အလိုက် ကာကွယ်ဆေးထိုးနှံမှု လွှမ်းခြုံနှုန်း","Vaccine":"ကာကွယ်ဆေး","Compare vaccination coverage between countries":"နိုင်ငံများအကြား ကာကွယ်ဆေးထိုးနှံမှု လွှမ်းခြုံနှုန်းကို နှိုင်းယှဉ်ရန်","First country":"ပထမနိုင်ငံ","Second country":"ဒုတိယနိုင်ငံ","Vaccine to compare":"နှိုင်းယှဉ်မည့် ကာကွယ်ဆေး","Compare regions":"ဒေသများကို နှိုင်းယှဉ်ရန်","Latest vaccination coverage comparison":"နောက်ဆုံးရ ကာကွယ်ဆေးထိုးနှံမှု လွှမ်းခြုံနှုန်းများကို နှိုင်းယှဉ်ခြင်း","Vaccination coverage dataset":"ကာကွယ်ဆေးထိုးနှံမှု လွှမ်းခြုံနှုန်း ဒေတာစု","🦠 Disease":"🦠 ရောဂါ","Disease breakdown":"ရောဂါအလိုက် ခွဲခြမ်းပြသမှု","Reported disease cases over time":"အချိန်အလိုက် အစီရင်ခံထားသော ရောဂါဖြစ်ပွားမှုများ","Selected country diseases over time":"အချိန်အလိုက် ရွေးချယ်ထားသော နိုင်ငံ၏ ရောဂါများ","Disease incidence rate over time":"အချိန်အလိုက် ရောဂါအသစ် ဖြစ်ပွားနှုန်း","📊 Dataset overview, filtered records and data preview":"📊 ဒေတာစု အနှစ်ချုပ်၊ စစ်ထုတ်ထားသော မှတ်တမ်းများနှင့် အကြိုကြည့်ရှုမှု","All records":"မှတ်တမ်းအားလုံး","Diseases":"ရောဂါများ","Download filtered records (CSV)":"စစ်ထုတ်ထားသော မှတ်တမ်းများ ဒေါင်းလုဒ်လုပ်ရန် (CSV)","ℹ️ Data sources and interpretation":"ℹ️ ဒေတာရင်းမြစ်များနှင့် အနက်ဖွင့်ဆိုချက်","Disease cases":"ရောဂါဖြစ်ပွားမှုများ","Vaccination coverage":"ကာကွယ်ဆေးထိုးနှံမှု လွှမ်းခြုံနှုန်း","Incidence rate":"ရောဂါအသစ် ဖြစ်ပွားနှုန်း"},"ta":{"🌍 Global Vaccination & Disease Dashboard":"🌍 உலகளாவிய தடுப்பூசி மற்றும் நோய் தரவுப் பலகை","Interactive world view · disease surveillance · vaccination coverage":"ஊடாடும் உலக வரைபடம் · நோய்க் கண்காணிப்பு · தடுப்பூசி பெற்றோர் விகிதம்","Disease":"நோய்","All diseases":"அனைத்து நோய்கள்","Year":"ஆண்டு","All years":"அனைத்து ஆண்டுகள்","Location":"இடம்","All locations":"அனைத்து இடங்கள்","🌐 Global Disease Cases Map":"🌐 உலகளாவிய நோய் பாதிப்புகளின் வரைபடம்","Cases":"பாதிப்புகள்","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"பூமிக்கோளத்தைச் சுழற்ற இழுக்கவும்; பெரிதாக்க அல்லது சிறிதாக்க உருட்டவும் அல்லது இரண்டு விரல்களைப் பயன்படுத்தவும். வடிகட்டிகளை வெறுமையாக விட்டால் அனைத்து மதிப்புகளும் காட்டப்படும்.","Filtered records":"வடிகட்டிய பதிவுகள்","Reported cases":"அறிக்கையிடப்பட்ட பாதிப்புகள்","Countries":"நாடுகள்","💉 Vaccination":"💉 தடுப்பூசி போடுதல்","Vaccination coverage over time":"காலப்போக்கில் தடுப்பூசி பெற்றோர் விகிதம்","Vaccine":"தடுப்பூசி","Compare vaccination coverage between countries":"நாடுகளுக்கிடையே தடுப்பூசி பெற்றோர் விகிதை ஒப்பிடுக","First country":"முதல் நாடு","Second country":"இரண்டாவது நாடு","Vaccine to compare":"ஒப்பிட வேண்டிய தடுப்பூசி","Compare regions":"பிராந்தியங்களை ஒப்பிடுக","Latest vaccination coverage comparison":"சமீபத்திய தடுப்பூசி பெற்றோர் விகிதம்களின் ஒப்பீடு","Vaccination coverage dataset":"தடுப்பூசி பெற்றோர் விகிதின் தரவுத்தொகுப்பு","🦠 Disease":"🦠 நோய்","Disease breakdown":"நோய் வாரியான பகிர்வு","Reported disease cases over time":"காலப்போக்கில் அறிக்கையிடப்பட்ட நோய் பாதிப்புகள்","Selected country diseases over time":"தேர்ந்தெடுத்த நாட்டில் காலப்போக்கில் நோய்கள்","Disease incidence rate over time":"காலப்போக்கில் புதிய நோய் பாதிப்பு விகிதம்","📊 Dataset overview, filtered records and data preview":"📊 தரவுத்தொகுப்பு சுருக்கம், வடிகட்டிய பதிவுகள் மற்றும் தரவு முன்னோட்டம்","All records":"அனைத்து பதிவுகள்","Diseases":"நோய்கள்","Download filtered records (CSV)":"வடிகட்டிய பதிவுகளைப் பதிவிறக்குக (CSV)","ℹ️ Data sources and interpretation":"ℹ️ தரவு மூலங்களும் விளக்கமும்","Disease cases":"நோய் பாதிப்புகள்","Vaccination coverage":"தடுப்பூசி பெற்றோர் விகிதம்","Incidence rate":"புதிய நோய் பாதிப்பு விகிதம்"},"ur":{"🌍 Global Vaccination & Disease Dashboard":"🌍 عالمی ویکسینیشن اور بیماریوں کا ڈیش بورڈ","Interactive world view · disease surveillance · vaccination coverage":"دنیا کا تعاملی نقشہ · بیماریوں کی نگرانی · ویکسینیشن کی شرح","Disease":"بیماری","All diseases":"تمام بیماریاں","Year":"سال","All years":"تمام سال","Location":"مقام","All locations":"تمام مقامات","🌐 Global Disease Cases Map":"🌐 بیماریوں کے کیسز کا عالمی نقشہ","Cases":"کیسز","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"گلوب کو گھمانے کے لیے کھینچیں؛ زوم کے لیے اسکرول کریں یا دو انگلیاں استعمال کریں۔ خالی فلٹرز تمام اقدار دکھاتے ہیں۔","Filtered records":"فلٹر شدہ ریکارڈ","Reported cases":"رپورٹ شدہ کیسز","Countries":"ممالک","💉 Vaccination":"💉 ویکسینیشن","Vaccination coverage over time":"وقت کے ساتھ ویکسینیشن کی شرح","Vaccine":"ویکسین","Compare vaccination coverage between countries":"ممالک کے درمیان ویکسینیشن کی شرح کا موازنہ","First country":"پہلا ملک","Second country":"دوسرا ملک","Vaccine to compare":"موازنے کے لیے ویکسین","Compare regions":"خطوں کا موازنہ","Latest vaccination coverage comparison":"ویکسینیشن کی تازہ ترین شرحوں کا موازنہ","Vaccination coverage dataset":"ویکسینیشن کی شرح کا ڈیٹا سیٹ","🦠 Disease":"🦠 بیماری","Disease breakdown":"بیماریوں کی تقسیم","Reported disease cases over time":"وقت کے ساتھ رپورٹ شدہ بیماریوں کے کیسز","Selected country diseases over time":"منتخب ملک کی بیماریوں میں وقت کے ساتھ تبدیلی","Disease incidence rate over time":"وقت کے ساتھ بیماری کے نئے کیسز کی شرح","📊 Dataset overview, filtered records and data preview":"📊 ڈیٹا سیٹ کا جائزہ، فلٹر شدہ ریکارڈ اور ڈیٹا کی پیشگی جھلک","All records":"تمام ریکارڈ","Diseases":"بیماریاں","Download filtered records (CSV)":"فلٹر شدہ ریکارڈ ڈاؤن لوڈ کریں (CSV)","ℹ️ Data sources and interpretation":"ℹ️ ڈیٹا کے ذرائع اور تشریح","Disease cases":"بیماریوں کے کیسز","Vaccination coverage":"ویکسینیشن کی شرح","Incidence rate":"نئے کیسز کی شرح"},"bn":{"🌍 Global Vaccination & Disease Dashboard":"🌍 বিশ্বব্যাপী টিকাদান ও রোগের ড্যাশবোর্ড","Interactive world view · disease surveillance · vaccination coverage":"ইন্টার‌্যাক্টিভ বিশ্ব মানচিত্র · রোগ নজরদারি · টিকাদানের আওতা","All diseases":"সব রোগ","All years":"সব বছর","All locations":"সব অবস্থান","🌐 Global Disease Cases Map":"🌐 বিশ্বব্যাপী রোগের ঘটনার মানচিত্র","Cases":"রোগের ঘটনা","Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values.":"ভূগোলক ঘোরাতে টানুন; বড় বা ছোট করতে স্ক্রল করুন অথবা দুই আঙুল ব্যবহার করুন। ফিল্টার খালি রাখলে সব মান দেখাবে।","Filtered records":"ফিল্টার করা রেকর্ড","Reported cases":"প্রতিবেদিত রোগের ঘটনা","Countries":"দেশসমূহ","💉 Vaccination":"💉 টিকাদান","Vaccination coverage over time":"সময়ের সঙ্গে টিকাদানের আওতা","Compare vaccination coverage between countries":"দেশগুলোর মধ্যে টিকাদানের আওতা তুলনা করুন","First country":"প্রথম দেশ","Second country":"দ্বিতীয় দেশ","Vaccine to compare":"তুলনা করার টিকা","Compare regions":"অঞ্চলগুলোর তুলনা করুন","Latest vaccination coverage comparison":"সর্বশেষ টিকাদানের আওতার তুলনা","Vaccination coverage dataset":"টিকাদানের আওতার ডেটাসেট","🦠 Disease":"🦠 রোগ","Disease breakdown":"রোগ অনুযায়ী বণ্টন","Reported disease cases over time":"সময়ের সঙ্গে প্রতিবেদিত রোগের ঘটনা","Selected country diseases over time":"সময়ের সঙ্গে নির্বাচিত দেশের রোগের চিত্র","Disease incidence rate over time":"সময়ের সঙ্গে রোগের নতুন ঘটনার হার","📊 Dataset overview, filtered records and data preview":"📊 ডেটাসেটের সারসংক্ষেপ, ফিল্টার করা রেকর্ড ও ডেটার পূর্বরূপ","All records":"সব রেকর্ড","Diseases":"রোগসমূহ","Download filtered records (CSV)":"ফিল্টার করা রেকর্ড ডাউনলোড করুন (CSV)","ℹ️ Data sources and interpretation":"ℹ️ ডেটার উৎস ও ব্যাখ্যা","Disease cases":"রোগের ঘটনা","Vaccination coverage":"টিকাদানের আওতা","Incidence rate":"নতুন রোগের ঘটনার হার"}}
# Localized dataset code descriptions and interpretation; raw values stay canonical.
_VACCINE_CONTENT = {"en":{"disease:CRS":"Congenital rubella syndrome","disease:DIPHTHERIA":"Diphtheria","disease:INVASIVE_MENING":"Invasive meningococcal disease","disease:MEASLES":"Measles","disease:MUMPS":"Mumps","disease:NTETANUS":"Neonatal tetanus","disease:PERTUSSIS":"Pertussis","disease:POLIO":"Poliomyelitis","disease:RUBELLA":"Rubella","disease:TTETANUS":"Total tetanus","disease:TYPHOID":"Typhoid","disease:YFEVER":"Yellow fever","disease:JAPENC":"Japanese encephalitis","antigen:BCG":"BCG (tuberculosis vaccine)","antigen:DTPCV1":"DTP-containing vaccine, dose 1","antigen:DTPCV3":"DTP-containing vaccine, dose 3","antigen:HEPB_BD":"Hepatitis B birth dose (within 24 hours)","antigen:HEPB_BDALL":"Hepatitis B birth doses, total (within and after 24 hours)","antigen:HEPB3":"Hepatitis B, dose 3","antigen:HIB3":"Hib, dose 3","antigen:HPV_FEM":"HPV, female, final dose","antigen:HPV_MALE":"HPV, male, final dose","antigen:IPV1":"Inactivated polio vaccine, dose 1","antigen:IPV2":"Inactivated polio vaccine, dose 2","antigen:MCV1":"Measles-containing vaccine, dose 1","antigen:MCV2":"Measles-containing vaccine, dose 2","antigen:PCV1":"Pneumococcal conjugate vaccine, dose 1","antigen:PCV2":"Pneumococcal conjugate vaccine, dose 2","antigen:PCV3":"Pneumococcal conjugate vaccine, final dose","antigen:POL3":"Polio, dose 3","antigen:RCV1":"Rubella-containing vaccine, dose 1","antigen:ROTA1":"Rotavirus, dose 1","antigen:ROTAC":"Rotavirus, final dose","antigen:YFV":"Yellow fever vaccine","coverage_category:ADMIN":"Administrative coverage","coverage_category:OFFICIAL":"Official coverage","Disease description":"Disease description","Vaccine description":"Vaccine description","Coverage category description":"Coverage category description","Target population":"Target population","Doses":"Doses","Denominator":"Denominator","Case totals reflect reported observations, not population-adjusted rates. Coverage charts show means of available observations and are not necessarily population-weighted. Region comparisons require a region field in the coverage data. Missing data does not mean zero cases or zero vaccination.":"Case totals reflect reported observations, not population-adjusted rates. Coverage charts show means of available observations and are not necessarily population-weighted. Region comparisons require a region field in the coverage data. Missing data does not mean zero cases or zero vaccination."},"my":{"disease:CRS":"မွေးရာပါ ဂျိုက်သိုးရောဂါလက္ခဏာစု","disease:DIPHTHERIA":"ဆုံဆို့နာ","disease:INVASIVE_MENING":"ပြင်းထန်သော မင်နင်ဂိုကော့ကပ် ပိုးဝင်ရောဂါ","disease:MEASLES":"ဝက်သက်","disease:MUMPS":"ပါးချိတ်ရောင်ရောဂါ","disease:NTETANUS":"မွေးကင်းစကလေး မေးခိုင်ရောဂါ","disease:PERTUSSIS":"ကြက်ညှာချောင်းဆိုးရောဂါ","disease:POLIO":"ပိုလီယို အကြောသေရောဂါ","disease:RUBELLA":"ဂျိုက်သိုး","disease:TTETANUS":"မေးခိုင်ရောဂါ စုစုပေါင်း","disease:TYPHOID":"တိုက်ဖွိုက် အူရောင်ငန်းဖျား","disease:YFEVER":"အဝါရောင်အဖျားရောဂါ","disease:JAPENC":"ဂျပန်ဦးနှောက်ရောင်ရောဂါ","antigen:BCG":"BCG တီဘီကာကွယ်ဆေး","antigen:DTPCV1":"ဆုံဆို့နာ၊ မေးခိုင်၊ ကြက်ညှာချောင်းဆိုး ကာကွယ်ဆေး ပထမအကြိမ်","antigen:DTPCV3":"ဆုံဆို့နာ၊ မေးခိုင်၊ ကြက်ညှာချောင်းဆိုး ကာကွယ်ဆေး တတိယအကြိမ်","antigen:HEPB_BD":"မွေးပြီး ၂၄ နာရီအတွင်း အသည်းရောင်အသားဝါ ဘီ ကာကွယ်ဆေး","antigen:HEPB_BDALL":"အသည်းရောင်အသားဝါ ဘီ မွေးစကာကွယ်ဆေး စုစုပေါင်း (၂၄ နာရီအတွင်းနှင့် နောက်ပိုင်း)","antigen:HEPB3":"အသည်းရောင်အသားဝါ ဘီ ကာကွယ်ဆေး တတိယအကြိမ်","antigen:HIB3":"Hib ပိုးကာကွယ်ဆေး တတိယအကြိမ်","antigen:HPV_FEM":"သားအိမ်ခေါင်းကင်ဆာဖြစ်စေသော HPV ပိုးကာကွယ်ဆေး အမျိုးသမီး နောက်ဆုံးအကြိမ်","antigen:HPV_MALE":"HPV ပိုးကာကွယ်ဆေး အမျိုးသား နောက်ဆုံးအကြိမ်","antigen:IPV1":"အာနိသင်မရှိအောင်ပြုလုပ်ထားသော ပိုလီယိုပိုးကာကွယ်ဆေး ပထမအကြိမ်","antigen:IPV2":"အာနိသင်မရှိအောင်ပြုလုပ်ထားသော ပိုလီယိုပိုးကာကွယ်ဆေး ဒုတိယအကြိမ်","antigen:MCV1":"ဝက်သက်ကာကွယ်ဆေး ပထမအကြိမ်","antigen:MCV2":"ဝက်သက်ကာကွယ်ဆေး ဒုတိယအကြိမ်","antigen:PCV1":"နျူမိုကော့ကပ်ပိုး ပေါင်းစပ်ကာကွယ်ဆေး ပထမအကြိမ်","antigen:PCV2":"နျူမိုကော့ကပ်ပိုး ပေါင်းစပ်ကာကွယ်ဆေး ဒုတိယအကြိမ်","antigen:PCV3":"နျူမိုကော့ကပ်ပိုး ပေါင်းစပ်ကာကွယ်ဆေး နောက်ဆုံးအကြိမ်","antigen:POL3":"ပိုလီယိုကာကွယ်ဆေး တတိယအကြိမ်","antigen:RCV1":"ဂျိုက်သိုးကာကွယ်ဆေး ပထမအကြိမ်","antigen:ROTA1":"ရိုတာဗိုင်းရပ်စ်ကာကွယ်ဆေး ပထမအကြိမ်","antigen:ROTAC":"ရိုတာဗိုင်းရပ်စ်ကာကွယ်ဆေး နောက်ဆုံးအကြိမ်","antigen:YFV":"အဝါရောင်အဖျား ကာကွယ်ဆေး","coverage_category:ADMIN":"အုပ်ချုပ်ရေးမှတ်တမ်းအရ ကာကွယ်ဆေးလွှမ်းခြုံမှု","coverage_category:OFFICIAL":"တရားဝင် ကာကွယ်ဆေးလွှမ်းခြုံမှု","Disease description":"ရောဂါဖော်ပြချက်","Vaccine description":"ကာကွယ်ဆေးဖော်ပြချက်","Coverage category description":"လွှမ်းခြုံမှုအမျိုးအစား ဖော်ပြချက်","Target population":"ရည်မှန်းထားသော လူဦးရေ","Doses":"ကာကွယ်ဆေးအကြိမ်ရေ","Denominator":"ပိုင်းခြေ","Case totals reflect reported observations, not population-adjusted rates. Coverage charts show means of available observations and are not necessarily population-weighted. Region comparisons require a region field in the coverage data. Missing data does not mean zero cases or zero vaccination.":"ရောဂါဖြစ်ပွားမှု စုစုပေါင်းသည် အစီရင်ခံထားသော အချက်အလက်များသာဖြစ်ပြီး လူဦးရေအလိုက် ချိန်ညှိထားသောနှုန်း မဟုတ်ပါ။ ကာကွယ်ဆေးလွှမ်းခြုံမှုဇယားများသည် ရရှိနိုင်သော အချက်အလက်များ၏ ပျမ်းမျှကို ပြသပြီး လူဦးရေအလိုက် အလေးပေးတွက်ချက်ထားသည်ဟု မဆိုလိုပါ။ ဒေသနှိုင်းယှဉ်ရန် လွှမ်းခြုံမှုဒေတာတွင် ဒေသအကွက် လိုအပ်သည်။ ဒေတာမရှိခြင်းသည် ရောဂါဖြစ်ပွားမှု သို့မဟုတ် ကာကွယ်ဆေးထိုးနှံမှု သုညဟု မဆိုလိုပါ။"},"es":{"disease:CRS":"Síndrome de rubéola congénita","disease:DIPHTHERIA":"Difteria","disease:INVASIVE_MENING":"Enfermedad meningocócica invasiva","disease:MEASLES":"Sarampión","disease:MUMPS":"Paperas","disease:NTETANUS":"Tétanos neonatal","disease:PERTUSSIS":"Tos ferina","disease:POLIO":"Poliomielitis","disease:RUBELLA":"Rubéola","disease:TTETANUS":"Tétanos total","disease:TYPHOID":"Fiebre tifoidea","disease:YFEVER":"Fiebre amarilla","disease:JAPENC":"Encefalitis japonesa","antigen:BCG":"BCG (vacuna contra la tuberculosis)","antigen:DTPCV1":"Vacuna con DTP, 1.ª dosis","antigen:DTPCV3":"Vacuna con DTP, 3.ª dosis","antigen:HEPB_BD":"Vacuna contra hepatitis B al nacer (dentro de 24 horas)","antigen:HEPB_BDALL":"Dosis al nacer contra hepatitis B, total (dentro y después de 24 horas)","antigen:HEPB3":"Hepatitis B, 3.ª dosis","antigen:HIB3":"Hib, 3.ª dosis","antigen:HPV_FEM":"VPH, mujeres, última dosis","antigen:HPV_MALE":"VPH, hombres, última dosis","antigen:IPV1":"Vacuna antipoliomielítica inactivada, 1.ª dosis","antigen:IPV2":"Vacuna antipoliomielítica inactivada, 2.ª dosis","antigen:MCV1":"Vacuna con componente antisarampionoso, 1.ª dosis","antigen:MCV2":"Vacuna con componente antisarampionoso, 2.ª dosis","antigen:PCV1":"Vacuna neumocócica conjugada, 1.ª dosis","antigen:PCV2":"Vacuna neumocócica conjugada, 2.ª dosis","antigen:PCV3":"Vacuna neumocócica conjugada, última dosis","antigen:POL3":"Polio, 3.ª dosis","antigen:RCV1":"Vacuna con componente antirrubeólico, 1.ª dosis","antigen:ROTA1":"Rotavirus, 1.ª dosis","antigen:ROTAC":"Rotavirus, última dosis","antigen:YFV":"Vacuna contra la fiebre amarilla","coverage_category:ADMIN":"Cobertura administrativa","coverage_category:OFFICIAL":"Cobertura oficial","Disease description":"Descripción de la enfermedad","Vaccine description":"Descripción de la vacuna","Coverage category description":"Descripción de categoría de cobertura","Target population":"Población objetivo","Doses":"Dosis","Denominator":"Denominador","Case totals reflect reported observations, not population-adjusted rates. Coverage charts show means of available observations and are not necessarily population-weighted. Region comparisons require a region field in the coverage data. Missing data does not mean zero cases or zero vaccination.":"Los totales de casos reflejan observaciones notificadas, no tasas ajustadas por población. Los gráficos de cobertura muestran medias de las observaciones disponibles y no necesariamente están ponderados por población. Las comparaciones regionales requieren un campo de región en los datos de cobertura. La falta de datos no significa cero casos ni cero vacunaciones."},"hy":{"disease:CRS":"Բնածին կարմրախտի համախտանիշ","disease:DIPHTHERIA":"Դիֆթերիա","disease:INVASIVE_MENING":"Ինվազիվ մենինգոկոկային հիվանդություն","disease:MEASLES":"Կարմրուկ","disease:MUMPS":"Խոզուկ","disease:NTETANUS":"Նորածնային փայտացում","disease:PERTUSSIS":"Կապույտ հազ","disease:POLIO":"Պոլիոմիելիտ","disease:RUBELLA":"Կարմրախտ","disease:TTETANUS":"Փայտացում՝ ընդհանուր","disease:TYPHOID":"Որովայնային տիֆ","disease:YFEVER":"Դեղին տենդ","disease:JAPENC":"Ճապոնական էնցեֆալիտ","antigen:BCG":"ԲՑԺ՝ տուբերկուլոզի դեմ պատվաստանյութ","antigen:DTPCV1":"Դիֆթերիայի, փայտացման և կապույտ հազի դեմ պատվաստանյութ՝ 1-ին դեղաչափ","antigen:DTPCV3":"Դիֆթերիայի, փայտացման և կապույտ հազի դեմ պատվաստանյութ՝ 3-րդ դեղաչափ","antigen:HEPB_BD":"Հեպատիտ Բ-ի դեմ պատվաստանյութ՝ ծնվելուց 24 ժամվա ընթացքում","antigen:HEPB_BDALL":"Հեպատիտ Բ-ի ծննդյան դեղաչափեր՝ ընդհանուր (24 ժամվա ընթացքում և հետո)","antigen:HEPB3":"Հեպատիտ Բ՝ 3-րդ դեղաչափ","antigen:HIB3":"Հիբ՝ 3-րդ դեղաչափ","antigen:HPV_FEM":"Մարդու պապիլոմավիրուս՝ իգական սեռ, վերջին դեղաչափ","antigen:HPV_MALE":"Մարդու պապիլոմավիրուս՝ արական սեռ, վերջին դեղաչափ","antigen:IPV1":"Պոլիոմիելիտի ինակտիվացված պատվաստանյութ՝ 1-ին դեղաչափ","antigen:IPV2":"Պոլիոմիելիտի ինակտիվացված պատվաստանյութ՝ 2-րդ դեղաչափ","antigen:MCV1":"Կարմրուկի դեմ պատվաստանյութ՝ 1-ին դեղաչափ","antigen:MCV2":"Կարմրուկի դեմ պատվաստանյութ՝ 2-րդ դեղաչափ","antigen:PCV1":"Պնևմոկոկային կոնյուգացված պատվաստանյութ՝ 1-ին դեղաչափ","antigen:PCV2":"Պնևմոկոկային կոնյուգացված պատվաստանյութ՝ 2-րդ դեղաչափ","antigen:PCV3":"Պնևմոկոկային կոնյուգացված պատվաստանյութ՝ վերջին դեղաչափ","antigen:POL3":"Պոլիոմիելիտ՝ 3-րդ դեղաչափ","antigen:RCV1":"Կարմրախտի դեմ պատվաստանյութ՝ 1-ին դեղաչափ","antigen:ROTA1":"Ռոտավիրուս՝ 1-ին դեղաչափ","antigen:ROTAC":"Ռոտավիրուս՝ վերջին դեղաչափ","antigen:YFV":"Դեղին տենդի դեմ պատվաստանյութ","coverage_category:ADMIN":"Վարչական տվյալներով ընդգրկում","coverage_category:OFFICIAL":"Պաշտոնական ընդգրկում","Disease description":"Հիվանդության նկարագրություն","Vaccine description":"Պատվաստանյութի նկարագրություն","Coverage category description":"Ընդգրկման կատեգորիայի նկարագրություն","Target population":"Թիրախային բնակչություն","Doses":"Դեղաչափեր","Denominator":"Հայտարար","Case totals reflect reported observations, not population-adjusted rates. Coverage charts show means of available observations and are not necessarily population-weighted. Region comparisons require a region field in the coverage data. Missing data does not mean zero cases or zero vaccination.":"Դեպքերի ընդհանուր թվերն արտացոլում են հաղորդված դիտարկումները, ոչ թե բնակչության թվով ճշգրտված ցուցանիշները։ Ընդգրկման գծապատկերները ցույց են տալիս առկա դիտարկումների միջինները և պարտադիր չէ, որ կշռված լինեն ըստ բնակչության։ Տարածաշրջանների համեմատության համար ընդգրկման տվյալներում անհրաժեշտ է տարածաշրջանի դաշտ։ Տվյալների բացակայությունը չի նշանակում դեպքերի կամ պատվաստումների զրոյական քանակ։"},"he":{"disease:CRS":"תסמונת אדמת מולדת","disease:DIPHTHERIA":"דיפתריה","disease:INVASIVE_MENING":"מחלה מנינגוקוקלית פולשנית","disease:MEASLES":"חצבת","disease:MUMPS":"חזרת","disease:NTETANUS":"טטנוס ילודים","disease:PERTUSSIS":"שעלת","disease:POLIO":"פוליומיאליטיס","disease:RUBELLA":"אדמת","disease:TTETANUS":"טטנוס – סך הכול","disease:TYPHOID":"טיפוס הבטן","disease:YFEVER":"קדחת צהובה","disease:JAPENC":"דלקת מוח יפנית","antigen:BCG":"BCG (חיסון נגד שחפת)","antigen:DTPCV1":"חיסון נגד דיפתריה, טטנוס ושעלת, מנה 1","antigen:DTPCV3":"חיסון נגד דיפתריה, טטנוס ושעלת, מנה 3","antigen:HEPB_BD":"חיסון נגד הפטיטיס B בלידה (בתוך 24 שעות)","antigen:HEPB_BDALL":"חיסון הפטיטיס B בלידה, סך הכול (בתוך 24 שעות ואחריהן)","antigen:HEPB3":"הפטיטיס B, מנה 3","antigen:HIB3":"Hib, מנה 3","antigen:HPV_FEM":"HPV, נקבות, מנה אחרונה","antigen:HPV_MALE":"HPV, זכרים, מנה אחרונה","antigen:IPV1":"חיסון פוליו מומת, מנה 1","antigen:IPV2":"חיסון פוליו מומת, מנה 2","antigen:MCV1":"חיסון המכיל רכיב נגד חצבת, מנה 1","antigen:MCV2":"חיסון המכיל רכיב נגד חצבת, מנה 2","antigen:PCV1":"חיסון פנאומוקוקלי מצומד, מנה 1","antigen:PCV2":"חיסון פנאומוקוקלי מצומד, מנה 2","antigen:PCV3":"חיסון פנאומוקוקלי מצומד, מנה אחרונה","antigen:POL3":"פוליו, מנה 3","antigen:RCV1":"חיסון המכיל רכיב נגד אדמת, מנה 1","antigen:ROTA1":"רוטה, מנה 1","antigen:ROTAC":"רוטה, מנה אחרונה","antigen:YFV":"חיסון נגד קדחת צהובה","coverage_category:ADMIN":"כיסוי מנהלי","coverage_category:OFFICIAL":"כיסוי רשמי","Disease description":"תיאור המחלה","Vaccine description":"תיאור החיסון","Coverage category description":"תיאור קטגוריית הכיסוי","Target population":"אוכלוסיית יעד","Doses":"מנות","Denominator":"מכנה","Case totals reflect reported observations, not population-adjusted rates. Coverage charts show means of available observations and are not necessarily population-weighted. Region comparisons require a region field in the coverage data. Missing data does not mean zero cases or zero vaccination.":"סכומי המקרים משקפים תצפיות מדווחות, ולא שיעורים מתוקננים לפי אוכלוסייה. תרשימי הכיסוי מציגים ממוצעים של התצפיות הזמינות ואינם בהכרח משוקללים לפי אוכלוסייה. השוואת אזורים מצריכה שדה אזור בנתוני הכיסוי. נתונים חסרים אינם מעידים על אפס מקרים או אפס חיסונים."},"ar":{"disease:CRS":"متلازمة الحصبة الألمانية الخلقية","disease:DIPHTHERIA":"الدفتيريا","disease:INVASIVE_MENING":"داء المكورات السحائية الغازي","disease:MEASLES":"الحصبة","disease:MUMPS":"النكاف","disease:NTETANUS":"الكزاز الوليدي","disease:PERTUSSIS":"السعال الديكي","disease:POLIO":"شلل الأطفال","disease:RUBELLA":"الحصبة الألمانية","disease:TTETANUS":"الكزاز الإجمالي","disease:TYPHOID":"حمى التيفوئيد","disease:YFEVER":"الحمى الصفراء","disease:JAPENC":"التهاب الدماغ الياباني","antigen:BCG":"لقاح السل BCG","antigen:DTPCV1":"لقاح يحتوي على DTP، الجرعة الأولى","antigen:DTPCV3":"لقاح يحتوي على DTP، الجرعة الثالثة","antigen:HEPB_BD":"لقاح التهاب الكبد B عند الولادة (خلال 24 ساعة)","antigen:HEPB_BDALL":"إجمالي جرعات التهاب الكبد B عند الولادة (خلال 24 ساعة وبعدها)","antigen:HEPB3":"التهاب الكبد B، الجرعة الثالثة","antigen:HIB3":"المستدمية النزلية من النوع ب، الجرعة الثالثة","antigen:HPV_FEM":"فيروس الورم الحليمي البشري، الإناث، الجرعة الأخيرة","antigen:HPV_MALE":"فيروس الورم الحليمي البشري، الذكور، الجرعة الأخيرة","antigen:IPV1":"لقاح شلل الأطفال المعطل، الجرعة الأولى","antigen:IPV2":"لقاح شلل الأطفال المعطل، الجرعة الثانية","antigen:MCV1":"لقاح يحتوي على مكون الحصبة، الجرعة الأولى","antigen:MCV2":"لقاح يحتوي على مكون الحصبة، الجرعة الثانية","antigen:PCV1":"لقاح المكورات الرئوية المقترن، الجرعة الأولى","antigen:PCV2":"لقاح المكورات الرئوية المقترن، الجرعة الثانية","antigen:PCV3":"لقاح المكورات الرئوية المقترن، الجرعة الأخيرة","antigen:POL3":"شلل الأطفال، الجرعة الثالثة","antigen:RCV1":"لقاح يحتوي على مكون الحصبة الألمانية، الجرعة الأولى","antigen:ROTA1":"فيروس الروتا، الجرعة الأولى","antigen:ROTAC":"فيروس الروتا، الجرعة الأخيرة","antigen:YFV":"لقاح الحمى الصفراء","coverage_category:ADMIN":"التغطية الإدارية","coverage_category:OFFICIAL":"التغطية الرسمية","Disease description":"وصف المرض","Vaccine description":"وصف اللقاح","Coverage category description":"وصف فئة التغطية","Target population":"السكان المستهدفون","Doses":"الجرعات","Denominator":"المقام","Case totals reflect reported observations, not population-adjusted rates. Coverage charts show means of available observations and are not necessarily population-weighted. Region comparisons require a region field in the coverage data. Missing data does not mean zero cases or zero vaccination.":"تعكس مجاميع الحالات المشاهدات المبلّغ عنها، لا المعدلات المعدلة بحسب السكان. تعرض مخططات التغطية متوسطات المشاهدات المتاحة، وليست بالضرورة مرجحة حسب السكان. تتطلب المقارنات الإقليمية وجود حقل المنطقة في بيانات التغطية. لا يعني نقص البيانات انعدام الحالات أو التطعيم."}}
for _locale, _labels in _VACCINE_CONTENT.items():
    _merge_locale_display_terms(_locale, _labels)
for _locale, _labels in _VACCINE_UI.items():
    _merge_locale_display_terms(_locale, _labels)
_ui_text = _network_language.language_menu()
_DISPLAY_LABELS = {
    "name": "Country", "code": "Country code", "disease": "Disease",
    "year": "Year", "cases": "Cases", "coverage": "Vaccination coverage",
    "incidence": "Incidence rate", "antigen": "Vaccine", "region": "Region",
    "who_region": "Region", "un_region": "Region", "coverage_category": "Coverage category",
    "disease_description": "Disease description", "antigen_description": "Vaccine description",
    "coverage_category_description": "Coverage category description", "target_number": "Target population",
    "doses": "Doses", "denominator": "Denominator",
}
def _chart_labels():
    return {key: _ui_text(label) for key, label in _DISPLAY_LABELS.items()}
def _table_labels(df):
    return {key: st.column_config.Column(_ui_text(label)) for key, label in _DISPLAY_LABELS.items() if key in df.columns}


_CODE_COLUMNS = ("disease", "antigen", "coverage_category")

def _code_description(column, value):
    if not isinstance(value, str):
        return None
    key = column + ":" + value
    translated = _ui_text(key)
    return translated if translated != key else None

def _code_label(column, value):
    description = _code_description(column, value)
    return f"{value} — {description}" if description else value

def _display_records(df):
    # Never mutate the source records or use display values for filtering or exports.
    display = df.copy()
    for column in _CODE_COLUMNS:
        if column not in display:
            continue
        description_col = column + "_description"
        if description_col in display:
            display[description_col] = [
                _code_description(column, code) or original
                for code, original in zip(df[column], df[description_col])
            ]
        display[column] = df[column].map(lambda value: _code_label(column, value))
    return display


st.markdown("""
<style>
.stApp {
    background: linear-gradient(
        135deg,
        #030B1B 0%,
        #092444 45%,
        #07172E 75%,
        #03101F 100%
    );
    color: #E6F5FF;
}

h1, h2, h3, p, label {
    color: #E6F5FF !important;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(9, 39, 73, 0.65);
    border-radius: 16px;
}
</style>
""", unsafe_allow_html=True)


st.markdown("""<style>
.block-container {padding-top:1rem;padding-bottom:1rem;max-width:1900px}
h1 {font-size:1.8rem!important;margin-bottom:.2rem!important}
h2,h3 {margin-top:.4rem!important}
[data-testid="stMetric"] {background:rgba(40,110,145,.12);border-radius:10px;padding:9px}
[data-testid="stVerticalBlockBorderWrapper"] {border-radius:14px}
@media(max-width:750px){.block-container{padding:0.6rem 0.6rem 1rem}h1{font-size:1.35rem!important}}
</style>""", unsafe_allow_html=True)
st.markdown("""
<style>
.stApp {
    background: linear-gradient(
        135deg,
        #030B1B 0%,
        #092444 45%,
        #07172E 75%,
        #03101F 100%
    );
    color: #E6F5FF;
}

h1, h2, h3, p, label {
    color: #E6F5FF !important;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(9, 39, 73, 0.65);
    border-radius: 16px;
}
</style>
""", unsafe_allow_html=True)


# Complete syringe-and-germ cartoon for Streamlit.
# Replace ONLY the previous components.html cartoon block with this block.
import streamlit.components.v1 as components

components.html(r'''
<!doctype html><html><head><meta charset="utf-8"><style>
*{box-sizing:border-box}html,body{margin:0;background:transparent;overflow:hidden}
.stage{position:relative;width:100%;height:210px;overflow:hidden;background:transparent;pointer-events:none}
.actor{position:absolute;width:82px;height:98px;top:32px;will-change:left,top,transform,opacity}
.actor svg{width:100%;height:100%;overflow:visible;filter:drop-shadow(0 3px 7px #10d7f955)}
.syringe{left:4%;animation:needle-route 18s linear infinite}
.germ{left:80%;animation:germ-route 18s linear infinite}
.syringe .barrel-green{transform-box:fill-box;transform-origin:center bottom;animation:fill-green 18s steps(1,end) infinite}
.syringe .look-happy{animation:show-happy-s 18s steps(1,end) infinite}
.syringe .look-search{animation:show-search-s 18s steps(1,end) infinite;opacity:0}
.syringe .look-win{animation:show-win-s 18s steps(1,end) infinite;opacity:0}
.germ .look-cheeky{animation:show-cheeky 18s steps(1,end) infinite}
.germ .look-shock{animation:show-shock 18s steps(1,end) infinite;opacity:0}
.germ .look-dizzy{animation:show-dizzy 18s steps(1,end) infinite;opacity:0}
.puff{position:absolute;left:80%;top:50px;font:35px system-ui;color:#b3f9eb;opacity:0;animation:puff-move 18s linear infinite}
@keyframes needle-route{
  0%,9%{left:4%;top:40px;transform:rotate(-12deg)}
  20%{left:27%;top:64px;transform:rotate(5deg)}
  29%{left:48%;top:30px;transform:rotate(-8deg)}
  35%{left:53%;top:48px;transform:rotate(12deg)}
  43%{left:38%;top:48px;transform:rotate(-12deg)}
  52%{left:57%;top:72px;transform:rotate(10deg)}
  60%{left:68%;top:62px;transform:rotate(-4deg)}
  66%,72%{left:72%;top:57px;transform:rotate(8deg)}
  82%{left:46%;top:35px;transform:rotate(-12deg)}
  100%{left:4%;top:40px;transform:rotate(-12deg)}
}
@keyframes germ-route{
  0%,9%{left:80%;top:40px;opacity:1;transform:scale(1) rotate(0)}
  20%{left:69%;top:80px;opacity:1;transform:scale(1) rotate(-14deg)}
  27%{left:76%;top:20px;opacity:1;transform:scale(1) rotate(15deg)}
  30%,37%{left:76%;top:20px;opacity:0;transform:scale(.1)}
  38%{left:26%;top:86px;opacity:0;transform:scale(.1)}
  40%{left:26%;top:86px;opacity:1;transform:scale(1.15) rotate(-15deg)}
  51%{left:70%;top:82px;opacity:1;transform:scale(1) rotate(15deg)}
  60%{left:78%;top:68px;opacity:1;transform:scale(.9)}
  66%{left:77%;top:64px;opacity:1;transform:scale(.7) rotate(20deg)}
  69%,73%{left:77%;top:64px;opacity:0;transform:scale(.05)}
  76%{left:22%;top:30px;opacity:0;transform:scale(.2)}
  79%{left:22%;top:30px;opacity:1;transform:scale(1.3) rotate(-20deg)}
  88%{left:64%;top:50px;opacity:1;transform:scale(1)}
  100%{left:80%;top:40px;opacity:1;transform:scale(1)}
}
@keyframes fill-green{0%,64%{opacity:0}65%,77%{opacity:.92}78%,100%{opacity:0}}
@keyframes show-happy-s{0%,28%{opacity:1}29%,44%{opacity:0}45%,62%{opacity:1}63%,78%{opacity:0}79%,100%{opacity:1}}
@keyframes show-search-s{0%,28%{opacity:0}29%,44%{opacity:1}45%,100%{opacity:0}}
@keyframes show-win-s{0%,62%{opacity:0}63%,78%{opacity:1}79%,100%{opacity:0}}
@keyframes show-cheeky{0%,24%{opacity:1}25%,38%{opacity:0}39%,49%{opacity:1}50%,79%{opacity:0}80%,100%{opacity:1}}
@keyframes show-shock{0%,24%{opacity:0}25%,38%{opacity:1}39%,49%{opacity:0}50%,70%{opacity:1}71%,100%{opacity:0}}
@keyframes show-dizzy{0%,70%{opacity:0}71%,79%{opacity:1}80%,100%{opacity:0}}
@keyframes puff-move{0%,27%{opacity:0;left:76%}29%{opacity:1;left:76%}33%{opacity:0;left:76%}34%,75%{opacity:0;left:22%}77%{opacity:1;left:22%}81%,100%{opacity:0;left:22%}}
@media(prefers-reduced-motion:reduce){.actor,.actor *, .puff{animation:none!important}.syringe{left:5%}.germ{left:80%}}
</style></head><body>
<div class="stage" aria-label="Playful animated syringe and germ chasing and hiding">
<div class="actor syringe"><svg viewBox="0 0 100 120" xmlns="http://www.w3.org/2000/svg" aria-label="Cartoon syringe">
  <g transform="rotate(32 50 60)">
   <rect x="32" y="24" width="36" height="72" rx="10" fill="#b9e9ff" stroke="#177cbd" stroke-width="4"/>
   <rect x="37" y="42" width="26" height="48" rx="5" fill="#ecffff"/>
   <rect class="barrel-green" x="37" y="42" width="26" height="48" rx="5" fill="#45e879" opacity="0"/>
   <rect x="27" y="16" width="46" height="10" rx="4" fill="#57b9e9" stroke="#177cbd" stroke-width="3"/>
   <rect x="45" y="3" width="10" height="15" rx="3" fill="#b9e9ff" stroke="#177cbd" stroke-width="3"/>
   <path d="M50 96 V111" stroke="#c6efff" stroke-width="6" stroke-linecap="round"/>
   <path d="M50 111 V118" stroke="#e8faff" stroke-width="2" stroke-linecap="round"/>
   <g class="look-happy"><ellipse cx="43" cy="52" rx="3" ry="5" fill="#173650"/><ellipse cx="57" cy="52" rx="3" ry="5" fill="#173650"/><path d="M41 65 Q50 75 59 65" fill="none" stroke="#173650" stroke-width="3" stroke-linecap="round"/></g>
   <g class="look-search"><path d="M38 46 L46 44 M54 44 L62 46" stroke="#173650" stroke-width="3"/><circle cx="43" cy="54" r="3" fill="#173650"/><circle cx="57" cy="54" r="3" fill="#173650"/><ellipse cx="50" cy="67" rx="4" ry="5" fill="#173650"/></g>
   <g class="look-win"><path d="M38 52 Q43 46 47 52 M53 52 Q57 46 62 52" fill="none" stroke="#173650" stroke-width="3"/><path d="M40 65 Q50 81 60 65" fill="#173650"/></g>
  </g></svg></div>
<div class="actor germ"><svg viewBox="0 0 100 110" xmlns="http://www.w3.org/2000/svg" aria-label="Cartoon spiky germ">
 <path d="M50 5 L59 17 L72 10 L75 25 L90 25 L85 39 L98 49 L85 58 L90 73 L75 75 L72 92 L59 85 L50 103 L41 85 L28 92 L25 75 L10 73 L15 58 L2 49 L15 39 L10 25 L25 25 L28 10 L41 17 Z" fill="#48e88c" stroke="#138a55" stroke-width="4" stroke-linejoin="round"/>
 <ellipse cx="34" cy="37" rx="11" ry="8" fill="#9bffc0" opacity=".55"/>
 <g class="look-cheeky"><ellipse cx="38" cy="45" rx="6" ry="8" fill="white"/><ellipse cx="62" cy="45" rx="6" ry="8" fill="white"/><circle cx="40" cy="46" r="3" fill="#173a2a"/><circle cx="64" cy="46" r="3" fill="#173a2a"/><path d="M35 65 Q50 79 65 62" fill="none" stroke="#173a2a" stroke-width="4" stroke-linecap="round"/></g>
 <g class="look-shock"><ellipse cx="38" cy="43" rx="9" ry="12" fill="white"/><ellipse cx="62" cy="43" rx="9" ry="12" fill="white"/><circle cx="39" cy="44" r="3" fill="#173a2a"/><circle cx="63" cy="44" r="3" fill="#173a2a"/><ellipse cx="50" cy="69" rx="7" ry="11" fill="#173a2a"/></g>
 <g class="look-dizzy"><path d="M31 38 L43 50 M43 38 L31 50 M57 38 L69 50 M69 38 L57 50" stroke="#173a2a" stroke-width="4" stroke-linecap="round"/><path d="M40 72 Q50 62 60 72" fill="none" stroke="#173a2a" stroke-width="4"/></g>
</svg></div><div class="puff">✧ ✦</div></div>
</body></html>
''', height=210, scrolling=False)


ROOT = Path(__file__).resolve().parent
SEARCH_DIRS = [ROOT / "cleaned_data", ROOT / "datasets", ROOT]

@st.cache_data(show_spinner=False)
def load_csv(keyword, preferred=None):
    paths = []
    for folder in SEARCH_DIRS:
        if folder.is_dir():
            paths.extend(folder.glob("*.csv"))
    if preferred:
        exact = [p for p in paths if p.name.lower() == preferred.lower()]
        paths = exact + [p for p in paths if p not in exact]
    for path in paths:
        if keyword in path.name.lower():
            try:
                return pd.read_csv(path, low_memory=False), path.name
            except Exception:
                pass
    return pd.DataFrame(), None

@st.cache_data(show_spinner=False)
def load_excel(keyword):
    for folder in SEARCH_DIRS:
        if folder.is_dir():
            for path in folder.glob("*.xlsx"):
                if keyword in path.name.lower():
                    try:
                        return pd.read_excel(path), path.name
                    except Exception:
                        pass
    return pd.DataFrame(), None

def canonical(df):
    """Normalize source headers without changing original files."""
    df = df.copy()
    df.columns = [str(c).strip().lower().replace(" ", "_") for c in df.columns]
    aliases = {
        "country": "name", "country_name": "name", "entity": "name",
        "iso3": "code", "iso_code": "code", "country_code": "code",
        "disease_name": "disease", "antigen_name": "antigen",
        "reported_cases": "cases", "number_of_cases": "cases",
        "vaccination_coverage": "coverage", "coverage_percent": "coverage",
        "incidence_rate": "incidence", "rate": "incidence",
    }
    for old, new in aliases.items():
        if old in df and new not in df:
            df = df.rename(columns={old:new})
    for col in ("year", "cases", "coverage", "incidence"):
        if col in df:
            df[col] = pd.to_numeric(df[col], errors="coerce")
    for col in ("name", "disease", "code", "antigen"):
        if col in df:
            df[col] = df[col].astype("string").str.strip()
    return df

def plot_empty(message):
    st.info(_ui_text(message))

def line_panel(df, x, y, color=None, height=235, title=None):
    if df.empty or x not in df or y not in df:
        plot_empty("No data available for these filters.")
        return
    fig = px.line(_display_records(df), x=x, y=y, color=color if color in df else None, markers=True, title=_ui_text(title) if title else None, labels=_chart_labels())
    fig.update_layout(height=height, margin=dict(l=4,r=4,t=35 if title else 8,b=8), legend=dict(orientation="h",y=-.25), template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar":False})

def bar_panel(df, x, y, height=235, horizontal=False):
    if df.empty:
        plot_empty("No matching data.")
        return
    fig = px.bar(_display_records(df), x=y if horizontal else x, y=x if horizontal else y, orientation="h" if horizontal else "v", color_discrete_sequence=["#56b8d2"], labels=_chart_labels())
    fig.update_layout(height=height, margin=dict(l=4,r=4,t=8,b=8), template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)")
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar":False})

cases, cases_source = load_csv("cases_incidence_merged", "cases_incidence_merged.csv")
if cases.empty:
    cases, cases_source = load_csv("reported-cases")
if cases.empty:
    cases, cases_source = load_csv("reported_cases")
coverage, coverage_source = load_csv("coverage")
if coverage.empty:
    coverage, coverage_source = load_excel("coverage")
incidence, incidence_source = load_csv("incidence-rate")
if incidence.empty:
    incidence, incidence_source = load_excel("incidence-rate")
cases, coverage, incidence = canonical(cases), canonical(coverage), canonical(incidence)

st.title(_ui_text("🌍 Global Vaccination & Disease Dashboard"))



st.caption(_ui_text("Interactive world view · disease surveillance · vaccination coverage"))
if cases.empty:
    st.error("No disease-case CSV found. Put dashboard_redesigned.py beside your cleaned_data folder containing cases_incidence_merged.csv, then refresh.")
    st.stop()
required = {"name", "disease", "year", "cases"}
if not required.issubset(cases.columns):
    st.error(f"Disease file '{cases_source}' needs columns {sorted(required)}. Found: {list(cases.columns)}")
    st.stop()

# Top filters: the only controls above the globe.
f1, f2, f3 = st.columns(3)
all_diseases = sorted(cases["disease"].dropna().unique().tolist())
all_years = sorted(cases["year"].dropna().astype(int).unique().tolist())
all_countries = sorted(cases["name"].dropna().unique().tolist())
with f1:
    chosen_diseases = st.multiselect(_ui_text("Disease"), all_diseases, format_func=lambda code: _code_label("disease", code), placeholder=_ui_text("All diseases"))
with f2:
    chosen_years = st.multiselect(_ui_text("Year"), all_years, placeholder=_ui_text("All years"))
with f3:
    chosen_countries = st.multiselect(_ui_text("Location"), all_countries, placeholder=_ui_text("All locations"))
filtered = cases.copy()
if chosen_diseases:
    filtered = filtered[filtered["disease"].isin(chosen_diseases)]
if chosen_years:
    filtered = filtered[filtered["year"].isin(chosen_years)]
if chosen_countries:
    filtered = filtered[filtered["name"].isin(chosen_countries)]
filtered = filtered.copy()
filtered["cases"] = filtered["cases"].fillna(0)

# Responsive layout: Streamlit columns stack on narrow screens.
left, middle, right = st.columns([1.05, 2.25, 1.05], gap="medium")
with middle:
    st.subheader(_ui_text("🌐 Global Disease Cases Map"))
    if "code" in filtered:
        country_cases = filtered.dropna(subset=["code"]).groupby(["code", "disease"], as_index=False)["cases"].sum()
        country_cases = country_cases[country_cases["code"].str.len()==3]
    else:
        country_cases = pd.DataFrame(columns=["code", "disease", "cases"])
    globe = go.Figure()
    if not country_cases.empty:
        globe.add_trace(go.Choropleth(locations=country_cases["code"], z=country_cases["cases"], locationmode="ISO-3", colorscale="Blues", marker_line_color="rgba(130,200,230,.35)", marker_line_width=.4, colorbar=dict(title=_ui_text("Cases"), len=.65, thickness=10), hovertemplate="%{location}<br>" + _ui_text("Cases") + ": %{z:,.0f}<extra></extra>"))
    globe.update_geos(projection_type="orthographic", showcoastlines=True, coastlinecolor="#6EDBFF", showland=True,
                      landcolor="#173C5B", showocean=True, oceancolor="#06182D", showlakes=True, lakecolor="#06182D",
                      bgcolor="rgba(0,0,0,0)")

    # Multicolored disease bubbles on the globe
    neon_colors = [
        "#FF00FF", "#00FFFF", "#39FF14", "#FFFF00",
        "#FF5F1F", "#FF1493", "#9D00FF", "#00FF7F",
        "#FF3131", "#00BFFF", "#FFD700", "#FF69B4"
    ]

    if not country_cases.empty:
        diseases = sorted(country_cases["disease"].dropna().unique())

        for i, disease in enumerate(diseases):
            disease_data = country_cases[
                country_cases["disease"] == disease
                ].copy()

            disease_data = disease_data[disease_data["cases"] > 0]

            if disease_data.empty:
                continue

            bubble_sizes = (
                    5 + 24 * (
                    disease_data["cases"] /
                    disease_data["cases"].max()
            ) ** 0.5
            )

            globe.add_trace(
                go.Scattergeo(
                    locations=disease_data["code"],
                    locationmode="ISO-3",
                    mode="markers",
                    marker=dict(
                        size=bubble_sizes,
                        color=neon_colors[i % len(neon_colors)],
                        opacity=0.45,
                        line=dict(color="white", width=0.5)
                    ),
                    text=[
                        f"{_code_label('disease', disease)}<br>{_ui_text('Cases')}: {cases:,.0f}"
                        for cases in disease_data["cases"]
                    ],
                    hovertemplate="%{location}<br>%{text}<extra></extra>",
                    name=str(_code_label("disease", disease)),
                    showlegend=False
                )
            )

    # Glowing blue elliptical ring beneath the globe
    # Glowing levitation halo beneath the globe
    for width, opacity, spread in [
        (22, 0.06, 0.05),
        (14, 0.12, 0.03),
        (8, 0.30, 0.015),
        (3, 0.95, 0.0),
    ]:
        globe.add_shape(
            type="circle",
            xref="paper",
            yref="paper",
            x0=0.18 - spread,
            y0=0.015 - spread / 3,
            x1=0.82 + spread,
            y1=0.055 + spread / 3,
            line=dict(
                color=f"rgba(0, 230, 255, {opacity})",
                width=width
            ),
            fillcolor="rgba(0,0,0,0)",
            layer="below"
        )

    globe.update_layout(height=510, margin=dict(l=0,r=0,t=0,b=0), paper_bgcolor="rgba(0,0,0,0)", dragmode="pan")
    st.plotly_chart(globe, use_container_width=True, config={"scrollZoom":True, "displaylogo":False})
    st.caption(_ui_text("Drag to rotate the globe; scroll or pinch to zoom. Blank filters mean all values."))
    a,b,c = st.columns(3)
    a.metric(_ui_text("Filtered records"),f"{len(filtered):,}")
    b.metric(_ui_text("Reported cases"),f"{filtered['cases'].sum():,.0f}")
    c.metric(_ui_text("Countries"),f"{filtered['name'].nunique():,}")

with left:
    st.subheader(_ui_text("💉 Vaccination"))
    if coverage.empty or not {"name","year","coverage"}.issubset(coverage.columns):
        st.info(_ui_text("Vaccination coverage data not found or missing required columns."))
    else:
        v = coverage.copy()
        if chosen_countries: v = v[v["name"].isin(chosen_countries)]
        if chosen_years: v = v[v["year"].isin(chosen_years)]
        if "coverage_category" in v:
            official = v[v["coverage_category"].str.upper().eq("OFFICIAL")]
            if not official.empty: v = official
        with st.container(border=True):
            st.markdown("**" + _ui_text("Vaccination coverage over time") + "**")
            if "antigen" in v:
                antigens = sorted(v["antigen"].dropna().unique().tolist())
                antigen = st.selectbox(_ui_text("Vaccine"), antigens, format_func=lambda code: _code_label("antigen", code), key="time_vaccine") if antigens else None
                if antigen: vtime = v[v["antigen"]==antigen]
                else: vtime = v
            else: vtime = v
            trend = vtime.groupby("year",as_index=False)["coverage"].mean().sort_values("year")
            line_panel(trend,"year","coverage",height=210)
        with st.expander(_ui_text("Compare vaccination coverage between countries")):
            countries_v = sorted(v["name"].dropna().unique().tolist())
            if len(countries_v)>=2:
                one = st.selectbox(_ui_text("First country"), countries_v, index=0, key="v_country_1")
                two = st.selectbox(_ui_text("Second country"), countries_v, index=1, key="v_country_2")
                subset = v[v["name"].isin([one,two])]
                if "antigen" in subset:
                    opts = sorted(subset["antigen"].dropna().unique().tolist())
                    if opts:
                        vac = st.selectbox(_ui_text("Vaccine to compare"),opts,format_func=lambda code: _code_label("antigen", code),key="v_compare_vaccine")
                        subset = subset[subset["antigen"]==vac]
                trend = subset.groupby(["year","name"],as_index=False)["coverage"].mean()
                line_panel(trend,"year","coverage","name")
                latest = subset.dropna(subset=["year","coverage"]).sort_values("year").groupby("name").tail(1)
                st.dataframe(latest[["name","year","coverage"]],hide_index=True,use_container_width=True,column_config=_table_labels(latest[["name","year","coverage"]]))
            else: st.info(_ui_text("Select data containing at least two countries."))
        with st.expander(_ui_text("Compare regions")):
            region_col = next((x for x in ("region","who_region","un_region") if x in v),None)
            if region_col:
                regions = sorted(v[region_col].dropna().unique().tolist())
                chosen_regions = st.multiselect(_ui_text("Regions"),regions,default=regions[:2])
                r = v[v[region_col].isin(chosen_regions)].groupby(["year",region_col],as_index=False)["coverage"].mean()
                line_panel(r,"year","coverage",region_col)
            else: st.info(_ui_text("No region column in the vaccination dataset."))
        with st.expander(_ui_text("Latest vaccination coverage comparison")):
            latest = v.dropna(subset=["year","coverage"]).sort_values("year").groupby("name").tail(1).sort_values("coverage",ascending=False).head(15)
            bar_panel(latest,"name","coverage",height=300,horizontal=True)
        with st.expander(_ui_text("Vaccination coverage dataset")):
            st.dataframe(_display_records(v.head(1000)),use_container_width=True,hide_index=True,column_config=_table_labels(v))

with right:
    st.subheader(_ui_text("🦠 Disease"))
    with st.container(border=True):
        st.markdown("**" + _ui_text("Disease breakdown") + "**")
        d = filtered.groupby("disease",as_index=False)["cases"].sum().sort_values("cases",ascending=False).head(12)
        bar_panel(d,"disease","cases",height=280,horizontal=True)
    with st.expander(_ui_text("Reported disease cases over time")):
        t = filtered.groupby("year",as_index=False)["cases"].sum().sort_values("year")
        line_panel(t,"year","cases")
    with st.expander(_ui_text("Selected country diseases over time")):
        c = filtered.groupby(["year","disease"],as_index=False)["cases"].sum()
        if len(c["disease"].unique())>12:
            top = filtered.groupby("disease")["cases"].sum().nlargest(12).index
            c = c[c["disease"].isin(top)]
        line_panel(c,"year","cases","disease",height=290)
    with st.expander(_ui_text("Disease incidence rate over time")):
        if "incidence" in filtered:
            i = filtered.groupby("year",as_index=False)["incidence"].mean()
            line_panel(i,"year","incidence")
        elif not incidence.empty and {"year","incidence"}.issubset(incidence.columns):
            i = incidence.copy()
            if chosen_countries and "name" in i: i=i[i["name"].isin(chosen_countries)]
            if chosen_diseases and "disease" in i: i=i[i["disease"].isin(chosen_diseases)]
            if chosen_years: i=i[i["year"].isin(chosen_years)]
            line_panel(i.groupby("year",as_index=False)["incidence"].mean(),"year","incidence")
        else: st.info(_ui_text("No incidence-rate column available."))

st.divider()
with st.expander(_ui_text("📊 Dataset overview, filtered records and data preview")):
    a,b,c=st.columns(3)
    a.metric(_ui_text("All records"),f"{len(cases):,}")
    b.metric(_ui_text("Filtered records"),f"{len(filtered):,}")
    c.metric(_ui_text("Diseases"),f"{filtered['disease'].nunique():,}")
    st.dataframe(_display_records(filtered.head(1000)),use_container_width=True,hide_index=True,column_config=_table_labels(filtered))
    st.download_button(_ui_text("Download filtered records (CSV)"),data=filtered.to_csv(index=False).encode("utf-8"),file_name="filtered_disease_records.csv",mime="text/csv")
with st.expander(_ui_text("ℹ️ Data sources and interpretation")):
    st.write(f"{_ui_text('Disease cases')}: {cases_source or _ui_text('not found')}; {_ui_text('Vaccination coverage')}: {coverage_source or _ui_text('not found')}; {_ui_text('Incidence rate')}: {incidence_source or _ui_text('not found')}.")
    st.caption(_ui_text("Case totals reflect reported observations, not population-adjusted rates. Coverage charts show means of available observations and are not necessarily population-weighted. Region comparisons require a region field in the coverage data. Missing data does not mean zero cases or zero vaccination."))
