"""مولّد تلقائياً — مكتبة bqplot لـ APL.

مكتبة bqplot للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bqplot، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BQPLOT_FUNCS = {
    "بقبلوت_افتراضي_تولتيب_تولتيب": "bqplot.default_tooltip.Tooltip",
    "بقبلوت_اكسيس_أساس_اكسيس": "bqplot.axes.BaseAxis",
    "بقبلوت_اكسيس_اكسيس": "bqplot.axes.Axis",
    "بقبلوت_اكسيس_ريجيستير_اكسيس": "bqplot.axes.register_axis",
    "بقبلوت_اكسيس_كولور_اكسيس": "bqplot.axes.ColorAxis",
    "بقبلوت_بلوتينج_ويدجيتس_رادار": "bqplot.plotting_widgets.Radar",
    "بقبلوت_بلوتينج_ويدجيتس_رادار_حدّث_باندس": "bqplot.plotting_widgets.Radar.update_bands",
    "بقبلوت_بلوتينج_ويدجيتس_رادار_حدّث_بيانات": "bqplot.plotting_widgets.Radar.update_data",
    "بقبلوت_بلوتينج_ويدجيتس_رادار_حدّث_فيل": "bqplot.plotting_widgets.Radar.update_fill",
    "بقبلوت_بلوتينج_ويدجيتس_رادار_ريسيت": "bqplot.plotting_widgets.Radar.reset",
    "بقبلوت_بلوتينج_ويدجيتس_رادار_عند_ليجيند_كليك": "bqplot.plotting_widgets.Radar.on_legend_click",
    "بقبلوت_بيبلوت_أغلق": "bqplot.pyplot.close",
    "بقبلوت_بيبلوت_اكسيس": "bqplot.pyplot.axes",
    "بقبلوت_بيبلوت_امسح": "bqplot.pyplot.clear",
    "بقبلوت_بيبلوت_بار": "bqplot.pyplot.bar",
    "بقبلوت_بيبلوت_باره": "bqplot.pyplot.barh",
    "بقبلوت_بيبلوت_بروش_سيليكتور": "bqplot.pyplot.brush_selector",
    "بقبلوت_بيبلوت_بروش_صحيح_سيليكتور": "bqplot.pyplot.brush_int_selector",
    "بقبلوت_بيبلوت_بلوت": "bqplot.pyplot.plot",
    "بقبلوت_بيبلوت_بوكسبلوت": "bqplot.pyplot.boxplot",
    "بقبلوت_بيبلوت_بي": "bqplot.pyplot.pie",
    "بقبلوت_بيبلوت_بين": "bqplot.pyplot.bin",
    "بقبلوت_بيبلوت_تيتل": "bqplot.pyplot.title",
    "بقبلوت_بيبلوت_جريدس": "bqplot.pyplot.grids",
    "بقبلوت_بيبلوت_جريدهيتماب": "bqplot.pyplot.gridheatmap",
    "بقبلوت_بيبلوت_جلب_كونتيكست": "bqplot.pyplot.get_context",
    "بقبلوت_بيبلوت_جيو": "bqplot.pyplot.geo",
    "بقبلوت_بيبلوت_سكاتير": "bqplot.pyplot.scatter",
    "بقبلوت_بيبلوت_سكاليس": "bqplot.pyplot.scales",
    "بقبلوت_بيبلوت_شو": "bqplot.pyplot.show",
    "بقبلوت_بيبلوت_صحيح_سيليكتور": "bqplot.pyplot.int_selector",
    "بقبلوت_بيبلوت_ضبط_كماب": "bqplot.pyplot.set_cmap",
    "بقبلوت_بيبلوت_ضبط_كونتيكست": "bqplot.pyplot.set_context",
    "بقبلوت_بيبلوت_ضبط_ليم": "bqplot.pyplot.set_lim",
    "بقبلوت_بيبلوت_فلين": "bqplot.pyplot.vline",
    "بقبلوت_بيبلوت_فهرس_سيليكتور": "bqplot.pyplot.index_selector",
    "بقبلوت_بيبلوت_فيجور": "bqplot.pyplot.figure",
    "بقبلوت_بيبلوت_كسلابيل": "bqplot.pyplot.xlabel",
    "بقبلوت_بيبلوت_كسليم": "bqplot.pyplot.xlim",
    "بقبلوت_بيبلوت_كورينت_فيجور": "bqplot.pyplot.current_figure",
    "بقبلوت_بيبلوت_لابيل": "bqplot.pyplot.label",
    "بقبلوت_بيبلوت_لاسو_سيليكتور": "bqplot.pyplot.lasso_selector",
    "بقبلوت_بيبلوت_ليجيند": "bqplot.pyplot.legend",
    "بقبلوت_بيبلوت_مولتي_سيليكتور": "bqplot.pyplot.multi_selector",
    "بقبلوت_بيبلوت_هاشابل": "bqplot.pyplot.hashable",
    "بقبلوت_بيبلوت_هلين": "bqplot.pyplot.hline",
    "بقبلوت_بيبلوت_هيتماب": "bqplot.pyplot.heatmap",
    "بقبلوت_بيبلوت_هيست": "bqplot.pyplot.hist",
    "بقبلوت_بيبلوت_وهلك": "bqplot.pyplot.ohlc",
    "بقبلوت_بيبلوت_يلابيل": "bqplot.pyplot.ylabel",
    "بقبلوت_بيبلوت_يليم": "bqplot.pyplot.ylim",
    "بقبلوت_بيبلوت_يمشو": "bqplot.pyplot.imshow",
    "بقبلوت_تريتس_تاريخ": "bqplot.traits.Date",
    "بقبلوت_تريتس_تاريخ_إلى_جسون": "bqplot.traits.date_to_json",
    "بقبلوت_تريتس_تاريخ_فاليدات": "bqplot.traits.Date.validate",
    "بقبلوت_تريتس_تاريخ_فروم_جسون": "bqplot.traits.date_from_json",
    "بقبلوت_تولبار_تولبار": "bqplot.toolbar.Toolbar",
    "بقبلوت_فيجور_فيجور": "bqplot.figure.Figure",
    "بقبلوت_فيجور_فيجور_جلب_بنج_بيانات": "bqplot.figure.Figure.get_png_data",
    "بقبلوت_فيجور_فيجور_جلب_سفج_بيانات": "bqplot.figure.Figure.get_svg_data",
    "بقبلوت_فيجور_فيجور_ساف_بنج": "bqplot.figure.Figure.save_png",
    "بقبلوت_فيجور_فيجور_ساف_سفج": "bqplot.figure.Figure.save_svg",
    "بقبلوت_ماركس_OHLC": "bqplot.marks.OHLC",
    "بقبلوت_ماركس_أسطر": "bqplot.marks.Lines",
    "بقبلوت_ماركس_بارس": "bqplot.marks.Bars",
    "بقبلوت_ماركس_بوكسبلوت": "bqplot.marks.Boxplot",
    "بقبلوت_ماركس_بي": "bqplot.marks.Pie",
    "بقبلوت_ماركس_بينس": "bqplot.marks.Bins",
    "بقبلوت_ماركس_بينس_بين_بيانات": "bqplot.marks.Bins.bin_data",
    "بقبلوت_ماركس_توبو_حمّل": "bqplot.marks.topo_load",
    "بقبلوت_ماركس_جراف": "bqplot.marks.Graph",
    "بقبلوت_ماركس_جريد_هيت_طبّق": "bqplot.marks.GridHeatMap",
    "بقبلوت_ماركس_ريجيستير_مارك": "bqplot.marks.register_mark",
    "بقبلوت_ماركس_سكاتير": "bqplot.marks.Scatter",
    "بقبلوت_ماركس_شاب": "bqplot.marks.shape",
    "بقبلوت_ماركس_طبّق": "bqplot.marks.Map",
    "بقبلوت_ماركس_فليكس_سطر": "bqplot.marks.FlexLine",
    "بقبلوت_ماركس_لابيل": "bqplot.marks.Label",
    "بقبلوت_ماركس_مارك": "bqplot.marks.Mark",
    "بقبلوت_ماركس_مارك_عند_باكجراوند_كليك": "bqplot.marks.Mark.on_background_click",
    "بقبلوت_ماركس_مارك_عند_كليك": "bqplot.marks.Mark.on_click",
    "بقبلوت_ماركس_مارك_عند_ليجيند_كليك": "bqplot.marks.Mark.on_legend_click",
    "بقبلوت_ماركس_مارك_عند_ليجيند_هوفير": "bqplot.marks.Mark.on_legend_hover",
    "بقبلوت_ماركس_مارك_عند_هوفير": "bqplot.marks.Mark.on_hover",
    "بقبلوت_ماركس_مارك_عند_يليمينت_كليك": "bqplot.marks.Mark.on_element_click",
    "بقبلوت_ماركس_هيت_طبّق": "bqplot.marks.HeatMap",
    "بقبلوت_ماركس_هيست": "bqplot.marks.Hist",
    "بقبلوت_ماركس_يماج": "bqplot.marks.Image",
    "بقبلوت_ماركيت_طبّق_ماركيت_طبّق": "bqplot.market_map.MarketMap",
    "بقبلوت_ماركيت_طبّق_ماركيت_طبّق_عند_هوفير": "bqplot.market_map.MarketMap.on_hover",
    "بقبلوت_ينتيراكتس_بان_زوم": "bqplot.interacts.PanZoom",
    "بقبلوت_ينتيراكتس_بانزوم": "bqplot.interacts.panzoom",
    "بقبلوت_ينتيراكتس_بروش_سيليكتور": "bqplot.interacts.BrushSelector",
    "بقبلوت_ينتيراكتس_بروش_ينتيرفال_سيليكتور": "bqplot.interacts.BrushIntervalSelector",
    "بقبلوت_ينتيراكتس_تو_D_سيليكتور": "bqplot.interacts.TwoDSelector",
    "بقبلوت_ينتيراكتس_ريجيستير_ينتيراكتيون": "bqplot.interacts.register_interaction",
    "بقبلوت_ينتيراكتس_سيليكتور": "bqplot.interacts.Selector",
    "بقبلوت_ينتيراكتس_سيليكتور_ريسيت": "bqplot.interacts.Selector.reset",
    "بقبلوت_ينتيراكتس_فاست_ينتيرفال_سيليكتور": "bqplot.interacts.FastIntervalSelector",
    "بقبلوت_ينتيراكتس_فهرس_سيليكتور": "bqplot.interacts.IndexSelector",
    "بقبلوت_ينتيراكتس_لاسو_سيليكتور": "bqplot.interacts.LassoSelector",
    "بقبلوت_ينتيراكتس_مولتي_سيليكتور": "bqplot.interacts.MultiSelector",
    "بقبلوت_ينتيراكتس_مولتي_سيليكتور_هيدين_سيليكتيد_تشانجيد": "bqplot.interacts.MultiSelector.hidden_selected_changed",
    "بقبلوت_ينتيراكتس_هاند_دراو": "bqplot.interacts.HandDraw",
    "بقبلوت_ينتيراكتس_واحد_D_سيليكتور": "bqplot.interacts.OneDSelector",
    "بقبلوت_ينتيراكتس_ينتيراكتيون": "bqplot.interacts.Interaction",
}

BQPLOT_CONSTS = {
    "بقبلوت_بيبلوت_PY2": "bqplot.pyplot.PY2",
}

IMPORT_MODULES = ['bqplot', 'bqplot.axes', 'bqplot.default_tooltip', 'bqplot.figure', 'bqplot.interacts', 'bqplot.market_map', 'bqplot.marks', 'bqplot.plotting_widgets', 'bqplot.pyplot', 'bqplot.toolbar', 'bqplot.traits']
IMPORT_CHECK = r"(?<![\w.])(?:bqplot)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BQPLOT_HELP = [
    "# bqplot - مكتبة bqplot للغة APL",
]

_BQPLOT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bqplot_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BQPLOT_CONSTS:
        return BQPLOT_CONSTS[word]
    if word in BQPLOT_FUNCS:
        return BQPLOT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BQPLOT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BQPLOT_TOKEN.sub(_bqplot_replace, text)
