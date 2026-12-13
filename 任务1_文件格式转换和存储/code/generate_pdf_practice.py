from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


PROJECT_DIR = Path(__file__).resolve().parents[1]
OUTPUT_DIR = PROJECT_DIR / "data" / "pdf"
FONT_PATH = Path(r"C:\Windows\Fonts\simhei.ttf")


DOCUMENTS = [
    {
        "filename": "练习PDF_01_数据采集.pdf",
        "title": "数据采集基础练习",
        "code": "DATA",
        "color": "#2563EB",
        "pages": [
            (
                "采集任务与数据来源",
                [
                    "本页用于模拟数据采集项目的第一阶段。实际项目中，需要先明确采集对象、数据范围、更新频率和保存位置，再决定使用网页接口、文件导入还是传感器读取。",
                    "常见数据来源包括公开数据平台、业务数据库、调查问卷、日志文件和设备记录。采集前应确认数据是否允许保存和二次使用。",
                ],
            ),
            (
                "文件格式与字段设计",
                [
                    "结构化数据通常保存为 CSV、Excel 或数据库表，半结构化数据常用 JSON 和 XML，网页、图片和音视频则属于非结构化数据。",
                    "字段名称应当保持稳定，同一含义只使用一种写法。日期、数值和分类字段需要在采集阶段明确格式，减少后续清洗工作。",
                ],
            ),
            (
                "缺失值与重复记录",
                [
                    "采集结果可能出现空值、格式错误和重复记录。处理前应先统计缺失比例，区分真正缺失与录入遗漏，不能直接删除所有异常行。",
                    "重复判断可以使用单字段唯一性，也可以组合多个字段进行比较。删除记录前应保留原始文件，并将处理过程写入日志。",
                ],
            ),
            (
                "数据质量检查",
                [
                    "质量检查包括完整性、准确性、一致性和时效性。数值字段可检查范围，日期字段可检查先后关系，分类字段可检查允许取值。",
                    "抽样人工核对适合检查内容本身是否正确，自动规则适合检查格式和边界。两种方法结合使用能够覆盖更多问题。",
                ],
            ),
            (
                "采集结果归档",
                [
                    "原始数据、清洗数据和最终分析数据应分层保存。文件名称应包含主题、日期和版本，避免使用“最终版”“最新版”等无法区分的名称。",
                    "提交实验前应检查文件能否重新打开、编码是否为 UTF-8、记录数量是否一致，并保存一份数据说明。",
                ],
            ),
        ],
    },
    {
        "filename": "练习PDF_02_数据库系统.pdf",
        "title": "数据库系统练习材料",
        "code": "DBS",
        "color": "#059669",
        "pages": [
            (
                "关系模型与数据表",
                [
                    "关系数据库使用二维表保存数据。每一行表示一条记录，每一列表示一个属性，主键用于唯一标识一行数据。",
                    "设计数据表时应选择能够稳定唯一的字段作为主键，并为经常用于筛选和连接的字段建立索引。",
                ],
            ),
            (
                "SQL 查询流程",
                [
                    "一条查询通常先确定数据来源，再通过 WHERE 过滤记录，通过 GROUP BY 汇总，最后使用 ORDER BY 排序并限制返回数量。",
                    "编写查询时应选择需要的字段，避免无意义地返回全部列。涉及多个表时，需要明确连接条件。",
                ],
            ),
            (
                "连接与聚合",
                [
                    "内连接只保留两表中满足连接条件的记录，左连接保留左表全部记录。连接条件错误可能造成结果重复或数量增加。",
                    "聚合函数通常与分组一起使用。统计结果为空时，需要检查数据是否存在、连接是否正确以及过滤条件是否过严。",
                ],
            ),
            (
                "事务与数据一致性",
                [
                    "事务把多条数据库操作组合为一个整体，要么全部成功，要么全部撤销。转账、库存扣减等场景都依赖事务保证一致性。",
                    "并发访问可能导致更新丢失或读取到中间状态。数据库通过锁和隔离级别控制并发行为，但不同级别会带来不同的性能影响。",
                ],
            ),
            (
                "索引与查询优化",
                [
                    "索引可以加快读取，但会增加写入成本和存储空间。是否建立索引应结合查询频率、数据量和选择性判断。",
                    "查看执行计划可以帮助发现全表扫描、错误的连接顺序和不必要的排序。优化查询前应先取得可重复的测量结果。",
                ],
            ),
        ],
    },
    {
        "filename": "练习PDF_03_计算机网络.pdf",
        "title": "计算机网络练习材料",
        "code": "NET",
        "color": "#D97706",
        "pages": [
            (
                "网络分层模型",
                [
                    "网络协议通常按层次组织。每一层只负责特定功能，并通过接口向相邻层提供服务，这样能够降低系统设计和维护的复杂度。",
                    "应用层关注业务数据，传输层负责端到端通信，网络层负责寻址和路由，链路层处理相邻节点之间的数据传输。",
                ],
            ),
            (
                "IP 地址与端口",
                [
                    "IP 地址标识网络中的主机，端口标识主机上的通信进程。一个 TCP 连接通常由源地址、源端口、目标地址和目标端口共同确定。",
                    "私有地址不能在公网直接路由。多个设备共享公网地址时，通常通过地址转换维护连接映射。",
                ],
            ),
            (
                "TCP 与 UDP",
                [
                    "TCP 提供可靠、有序的字节流，适合文件传输和网页请求。UDP 不保证到达和顺序，但开销较小，适合实时音视频和部分查询协议。",
                    "可靠性不是所有应用的共同要求。选择协议时应考虑延迟、丢包容忍度、是否需要重传以及连接状态管理成本。",
                ],
            ),
            (
                "HTTP 请求与响应",
                [
                    "HTTP 请求包含方法、路径、请求头和可选请求体。响应包含状态码、响应头和响应体，状态码用于快速判断请求处理结果。",
                    "缓存、认证和内容类型等信息由请求头与响应头传递。调试接口时可以结合浏览器开发者工具查看完整请求过程。",
                ],
            ),
            (
                "网络故障排查",
                [
                    "排查网络问题时可以从本机地址、默认网关、域名解析、端口连通性和应用日志逐层检查，避免一开始就修改全部配置。",
                    "ping 用于检查基本连通性，traceroute 用于观察路径，telnet 或客户端程序用于检查端口和应用协议。",
                ],
            ),
        ],
    },
]


def register_fonts():
    if not FONT_PATH.exists():
        raise FileNotFoundError(f"找不到中文字体：{FONT_PATH}")
    pdfmetrics.registerFont(TTFont("SimHei", str(FONT_PATH)))


def build_styles():
    styles = getSampleStyleSheet()
    return {
        "title": ParagraphStyle(
            "TitleCN",
            parent=styles["Title"],
            fontName="SimHei",
            fontSize=23,
            leading=30,
            alignment=TA_LEFT,
            spaceAfter=8 * mm,
        ),
        "subtitle": ParagraphStyle(
            "SubtitleCN",
            parent=styles["Normal"],
            fontName="SimHei",
            fontSize=10,
            leading=16,
            textColor=colors.HexColor("#475569"),
        ),
        "section": ParagraphStyle(
            "SectionCN",
            parent=styles["Heading2"],
            fontName="SimHei",
            fontSize=16,
            leading=22,
            spaceAfter=6 * mm,
        ),
        "body": ParagraphStyle(
            "BodyCN",
            parent=styles["BodyText"],
            fontName="SimHei",
            fontSize=11,
            leading=20,
            spaceAfter=5 * mm,
            firstLineIndent=22,
        ),
        "marker": ParagraphStyle(
            "MarkerCN",
            parent=styles["Normal"],
            fontName="SimHei",
            fontSize=18,
            leading=24,
            alignment=TA_CENTER,
            textColor=colors.white,
        ),
    }


def make_page_callback(spec):
    accent = colors.HexColor(spec["color"])

    def draw_header_footer(canvas, doc):
        canvas.saveState()
        page_width, page_height = A4
        page_index = doc.page - 1

        canvas.setFillColor(accent)
        canvas.rect(0, page_height - 17 * mm, page_width, 17 * mm, fill=1, stroke=0)
        canvas.setFillColor(colors.white)
        canvas.setFont("SimHei", 10)
        canvas.drawString(20 * mm, page_height - 10.5 * mm, spec["title"])
        canvas.drawRightString(
            page_width - 20 * mm,
            page_height - 10.5 * mm,
            f"第 {doc.page} 页  |  索引 {page_index}",
        )

        canvas.setStrokeColor(colors.HexColor("#CBD5E1"))
        canvas.setLineWidth(0.6)
        canvas.line(20 * mm, 17 * mm, page_width - 20 * mm, 17 * mm)
        canvas.setFillColor(colors.HexColor("#64748B"))
        canvas.setFont("SimHei", 8)
        canvas.drawString(20 * mm, 11 * mm, "PDF 页面选择与合并练习")
        canvas.drawRightString(
            page_width - 20 * mm,
            11 * mm,
            f"页面标识：{spec['code']}-{doc.page:02d}",
        )
        canvas.restoreState()

    return draw_header_footer


def build_document(spec, styles):
    output_path = OUTPUT_DIR / spec["filename"]
    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=A4,
        leftMargin=20 * mm,
        rightMargin=20 * mm,
        topMargin=29 * mm,
        bottomMargin=24 * mm,
        title=spec["title"],
        author="数据采集与预处理实验",
    )
    accent = colors.HexColor(spec["color"])
    story = []

    for page_index, (heading, paragraphs) in enumerate(spec["pages"]):
        story.extend(
            [
                Paragraph(heading, styles["section"]),
                Paragraph(
                    "从这份 PDF 中选择需要的页面时，请记录顶部显示的零索引。",
                    styles["subtitle"],
                ),
                Spacer(1, 7 * mm),
            ]
        )

        marker = Table(
            [[Paragraph(f"{spec['code']}-{page_index + 1:02d}", styles["marker"])]],
            colWidths=[150 * mm],
            rowHeights=[18 * mm],
        )
        marker.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, -1), accent),
                    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                    ("BOX", (0, 0), (-1, -1), 0.6, accent),
                ]
            )
        )
        story.extend([marker, Spacer(1, 9 * mm)])

        content = KeepTogether(
            [
                *[Paragraph(text, styles["body"]) for text in paragraphs],
                Paragraph(
                    f"本页内容仅用于 PDF 页面读取、选择与合并练习。"
                    f"若需要选择本页，应使用索引 {page_index}。",
                    styles["subtitle"],
                ),
            ]
        )
        story.append(content)

        if page_index != len(spec["pages"]) - 1:
            story.append(PageBreak())

    doc.build(story, onFirstPage=make_page_callback(spec), onLaterPages=make_page_callback(spec))
    return output_path


def main():
    register_fonts()
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    styles = build_styles()
    for spec in DOCUMENTS:
        path = build_document(spec, styles)
        print(f"{path.name}: 5 pages")


if __name__ == "__main__":
    main()
