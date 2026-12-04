"""مولّد تلقائياً — مكتبة yourdfpy لـ APL.

مكتبة yourdfpy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية yourdfpy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YOURDFPY_FUNCS = {
    "ياوردفبي_فيز_بارس_ارجس": "yourdfpy.viz.parse_args",
    "ياوردفبي_فيز_جينيرات_جوينت_حد_تراجيكتوري": "yourdfpy.viz.generate_joint_limit_trajectory",
    "ياوردفبي_فيز_سيتوب_تسجيل": "yourdfpy.viz.setup_logging",
    "ياوردفبي_فيز_شغّل": "yourdfpy.viz.run",
    "ياوردفبي_فيز_فيوير_رد_نداء": "yourdfpy.viz.viewer_callback",
    "ياوردفبي_فيز_مين": "yourdfpy.viz.main",
    "ياوردفبي_وردف_URDF": "yourdfpy.urdf.URDF",
    "ياوردفبي_وردف_URDF_اتريبوت_قيمة_خطأ": "yourdfpy.urdf.URDFAttributeValueError",
    "ياوردفبي_وردف_URDF_اكتب_كسمل": "yourdfpy.urdf.URDF.write_xml",
    "ياوردفبي_وردف_URDF_اكتب_كسمل_ملف": "yourdfpy.urdf.URDF.write_xml_file",
    "ياوردفبي_وردف_URDF_اكتب_كسمل_نص": "yourdfpy.urdf.URDF.write_xml_string",
    "ياوردفبي_وردف_URDF_امسح_يرورس": "yourdfpy.urdf.URDF.clear_errors",
    "ياوردفبي_وردف_URDF_بروكين_ريف_خطأ": "yourdfpy.urdf.URDFBrokenRefError",
    "ياوردفبي_وردف_URDF_جلب_ترانسفورم": "yourdfpy.urdf.URDF.get_transform",
    "ياوردفبي_وردف_URDF_حدّث_كفج": "yourdfpy.urdf.URDF.update_cfg",
    "ياوردفبي_وردف_URDF_حمّل": "yourdfpy.urdf.URDF.load",
    "ياوردفبي_وردف_URDF_خطأ": "yourdfpy.urdf.URDFError",
    "ياوردفبي_وردف_URDF_ساف_فاليداتيون_خطأ": "yourdfpy.urdf.URDFSaveValidationError",
    "ياوردفبي_وردف_URDF_شو": "yourdfpy.urdf.URDF.show",
    "ياوردفبي_وردف_URDF_فاليدات": "yourdfpy.urdf.URDF.validate",
    "ياوردفبي_وردف_URDF_فاليدات_فيليناميس": "yourdfpy.urdf.URDF.validate_filenames",
    "ياوردفبي_وردف_URDF_قسّم_الونج_جوينتس": "yourdfpy.urdf.URDF.split_along_joints",
    "ياوردفبي_وردف_URDF_مالفورميد_خطأ": "yourdfpy.urdf.URDFMalformedError",
    "ياوردفبي_وردف_URDF_ونسوبورتيد_خطأ": "yourdfpy.urdf.URDFUnsupportedError",
    "ياوردفبي_وردف_URDF_يحتوي": "yourdfpy.urdf.URDF.contains",
    "ياوردفبي_وردف_URDF_ينكومبليت_خطأ": "yourdfpy.urdf.URDFIncompleteError",
    "ياوردفبي_وردف_ابلي_فيسوال_كولور": "yourdfpy.urdf.apply_visual_color",
    "ياوردفبي_وردف_اكتواتور": "yourdfpy.urdf.Actuator",
    "ياوردفبي_وردف_بوكس": "yourdfpy.urdf.Box",
    "ياوردفبي_وردف_ترانسميسيون": "yourdfpy.urdf.Transmission",
    "ياوردفبي_وردف_ترانسميسيون_جوينت": "yourdfpy.urdf.TransmissionJoint",
    "ياوردفبي_وردف_تيكستور": "yourdfpy.urdf.Texture",
    "ياوردفبي_وردف_جوينت": "yourdfpy.urdf.Joint",
    "ياوردفبي_وردف_جيوميتري": "yourdfpy.urdf.Geometry",
    "ياوردفبي_وردف_حد": "yourdfpy.urdf.Limit",
    "ياوردفبي_وردف_ديناميكس": "yourdfpy.urdf.Dynamics",
    "ياوردفبي_وردف_روبوت": "yourdfpy.urdf.Robot",
    "ياوردفبي_وردف_سافيتي_كونترولير": "yourdfpy.urdf.SafetyController",
    "ياوردفبي_وردف_سفير": "yourdfpy.urdf.Sphere",
    "ياوردفبي_وردف_سيليندير": "yourdfpy.urdf.Cylinder",
    "ياوردفبي_وردف_فاليداتيون_هاندلير_صارم": "yourdfpy.urdf.validation_handler_strict",
    "ياوردفبي_وردف_فيسوال": "yourdfpy.urdf.Visual",
    "ياوردفبي_وردف_فيلينام_هاندلير_أضف_بريفيكس": "yourdfpy.urdf.filename_handler_add_prefix",
    "ياوردفبي_وردف_فيلينام_هاندلير_ابسولوت_2_ريلاتيف": "yourdfpy.urdf.filename_handler_absolute2relative",
    "ياوردفبي_وردف_فيلينام_هاندلير_ريلاتيف": "yourdfpy.urdf.filename_handler_relative",
    "ياوردفبي_وردف_فيلينام_هاندلير_ريلاتيف_إلى_وردف_ملف": "yourdfpy.urdf.filename_handler_relative_to_urdf_file",
    "ياوردفبي_وردف_فيلينام_هاندلير_ريلاتيف_إلى_وردف_ملف_ريكورسيف": "yourdfpy.urdf.filename_handler_relative_to_urdf_file_recursive",
    "ياوردفبي_وردف_فيلينام_هاندلير_ماجيك": "yourdfpy.urdf.filename_handler_magic",
    "ياوردفبي_وردف_فيلينام_هاندلير_ميتا": "yourdfpy.urdf.filename_handler_meta",
    "ياوردفبي_وردف_فيلينام_هاندلير_نول": "yourdfpy.urdf.filename_handler_null",
    "ياوردفبي_وردف_فيلينام_هاندلير_يجنور_ديريكتيف": "yourdfpy.urdf.filename_handler_ignore_directive",
    "ياوردفبي_وردف_فيلينام_هاندلير_يجنور_ديريكتيف_باكاج": "yourdfpy.urdf.filename_handler_ignore_directive_package",
    "ياوردفبي_وردف_كاليبراتيون": "yourdfpy.urdf.Calibration",
    "ياوردفبي_وردف_كولور": "yourdfpy.urdf.Color",
    "ياوردفبي_وردف_كوليسيون": "yourdfpy.urdf.Collision",
    "ياوردفبي_وردف_لينك": "yourdfpy.urdf.Link",
    "ياوردفبي_وردف_ماتيريال": "yourdfpy.urdf.Material",
    "ياوردفبي_وردف_ميش": "yourdfpy.urdf.Mesh",
    "ياوردفبي_وردف_ميميك": "yourdfpy.urdf.Mimic",
    "ياوردفبي_وردف_ينيرتيال": "yourdfpy.urdf.Inertial",
}

YOURDFPY_CONSTS = {
    "ياوردفبي_وردف_يكواليتي_توليرانك": "yourdfpy.urdf.EQUALITY_TOLERANCE",
}

IMPORT_MODULES = ['yourdfpy', 'yourdfpy.urdf', 'yourdfpy.viz']
IMPORT_CHECK = r"(?<![\w.])(?:yourdfpy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YOURDFPY_HELP = [
    "# yourdfpy - مكتبة yourdfpy للغة APL",
]

_YOURDFPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _yourdfpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YOURDFPY_CONSTS:
        return YOURDFPY_CONSTS[word]
    if word in YOURDFPY_FUNCS:
        return YOURDFPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YOURDFPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YOURDFPY_TOKEN.sub(_yourdfpy_replace, text)
