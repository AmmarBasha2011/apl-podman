"""مولّد تلقائياً — مكتبة podman لـ APL.

مكتبة podman للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية podman، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PODMAN_FUNCS = {
    "بودمان_ابي_اوتبوت_وتيلس_ديموكس_اوتبوت": "podman.api.output_utils.demux_output",
    "بودمان_ابي_بارس_وتيلس_بارس_ريبوسيتوري": "podman.api.parse_utils.parse_repository",
    "بودمان_ابي_بارس_وتيلس_بريبار_تيميستامب": "podman.api.parse_utils.prepare_timestamp",
    "بودمان_ابي_بارس_وتيلس_بريبار_سيدر": "podman.api.parse_utils.prepare_cidr",
    "بودمان_ابي_بارس_وتيلس_تدفق_فراميس": "podman.api.parse_utils.stream_frames",
    "بودمان_ابي_بارس_وتيلس_تدفق_هيلبير": "podman.api.parse_utils.stream_helper",
    "بودمان_ابي_بارس_وتيلس_ديكود_هيدير": "podman.api.parse_utils.decode_header",
    "بودمان_ابي_بارس_وتيلس_فراميس": "podman.api.parse_utils.frames",
    "بودمان_ابي_تار_وتيلس_إنشاء_تار": "podman.api.tar_utils.create_tar",
    "بودمان_ابي_تار_وتيلس_بريبار_كونتينيرفيل": "podman.api.tar_utils.prepare_containerfile",
    "بودمان_ابي_تار_وتيلس_بريبار_كونتينيريجنور": "podman.api.tar_utils.prepare_containerignore",
    "بودمان_ابي_سش_SSH_ادابتير": "podman.api.ssh.SSHAdapter",
    "بودمان_ابي_سش_SSH_ادابتير_ينيت_بولماناجير": "podman.api.ssh.SSHAdapter.init_poolmanager",
    "بودمان_ابي_سش_SSH_بول_ماناجير": "podman.api.ssh.SSHPoolManager",
    "بودمان_ابي_سش_SSH_سوكيت": "podman.api.ssh.SSHSocket",
    "بودمان_ابي_سش_SSH_سوكيت_أغلق": "podman.api.ssh.SSHSocket.close",
    "بودمان_ابي_سش_SSH_سوكيت_ريكف": "podman.api.ssh.SSHSocket.recv",
    "بودمان_ابي_سش_SSH_سوكيت_سيند": "podman.api.ssh.SSHSocket.send",
    "بودمان_ابي_سش_SSH_سوكيت_كونيكت": "podman.api.ssh.SSHSocket.connect",
    "بودمان_ابي_سش_SSH_كونيكتيون": "podman.api.ssh.SSHConnection",
    "بودمان_ابي_سش_SSH_كونيكتيون_بول": "podman.api.ssh.SSHConnectionPool",
    "بودمان_ابي_سش_SSH_كونيكتيون_كونيكت": "podman.api.ssh.SSHConnection.connect",
    "بودمان_ابي_كلينت_API_ريسبونس": "podman.api.client.APIResponse",
    "بودمان_ابي_كلينت_API_ريسبونس_ريس_فور_ستاتوس": "podman.api.client.APIResponse.raise_for_status",
    "بودمان_ابي_كلينت_API_كلينت": "podman.api.client.APIClient",
    "بودمان_ابي_كلينت_API_كلينت_احذف": "podman.api.client.APIClient.delete",
    "بودمان_ابي_كلينت_API_كلينت_بوت": "podman.api.client.APIClient.put",
    "بودمان_ابي_كلينت_API_كلينت_بوست": "podman.api.client.APIClient.post",
    "بودمان_ابي_كلينت_API_كلينت_جلب": "podman.api.client.APIClient.get",
    "بودمان_ابي_كلينت_API_كلينت_رأس": "podman.api.client.APIClient.head",
    "بودمان_ابي_كلينت_باراميتير_ديبريكاتيون_وارنينج": "podman.api.client.ParameterDeprecationWarning",
    "بودمان_ابي_مسار_وتيلس_جلب_رونتيم_دير": "podman.api.path_utils.get_runtime_dir",
    "بودمان_ابي_مسار_وتيلس_جلب_كسدج_إعداد_هوم": "podman.api.path_utils.get_xdg_config_home",
    "بودمان_ابي_هتب_وتيلس_بريبار_بودي": "podman.api.http_utils.prepare_body",
    "بودمان_ابي_هتب_وتيلس_بريبار_فيلتيرس": "podman.api.http_utils.prepare_filters",
    "بودمان_ابي_هتب_وتيلس_ينكود_اوث_هيدير": "podman.api.http_utils.encode_auth_header",
    "بودمان_ابي_ودس_UDS_ادابتير": "podman.api.uds.UDSAdapter",
    "بودمان_ابي_ودس_UDS_ادابتير_ينيت_بولماناجير": "podman.api.uds.UDSAdapter.init_poolmanager",
    "بودمان_ابي_ودس_UDS_بول_ماناجير": "podman.api.uds.UDSPoolManager",
    "بودمان_ابي_ودس_UDS_سوكيت": "podman.api.uds.UDSSocket",
    "بودمان_ابي_ودس_UDS_سوكيت_كونيكت": "podman.api.uds.UDSSocket.connect",
    "بودمان_ابي_ودس_UDS_كونيكتيون": "podman.api.uds.UDSConnection",
    "بودمان_ابي_ودس_UDS_كونيكتيون_بول": "podman.api.uds.UDSConnectionPool",
    "بودمان_ابي_ودس_UDS_كونيكتيون_كونيكت": "podman.api.uds.UDSConnection.connect",
    "بودمان_تلسكونفيج_TLS_إعداد": "podman.tlsconfig.TLSConfig",
    "بودمان_تلسكونفيج_TLS_إعداد_كونفيجور_كلينت": "podman.tlsconfig.TLSConfig.configure_client",
    "بودمان_كلينت_بودمان_كلينت": "podman.client.PodmanClient",
    "بودمان_كلينت_بودمان_كلينت_أغلق": "podman.client.PodmanClient.close",
    "بودمان_كلينت_بودمان_كلينت_بودس": "podman.client.PodmanClient.pods",
    "بودمان_كلينت_بودمان_كلينت_بينج": "podman.client.PodmanClient.ping",
    "بودمان_كلينت_بودمان_كلينت_دف": "podman.client.PodmanClient.df",
    "بودمان_كلينت_بودمان_كلينت_سيستيم": "podman.client.PodmanClient.system",
    "بودمان_كلينت_بودمان_كلينت_سيكريتس": "podman.client.PodmanClient.secrets",
    "بودمان_كلينت_بودمان_كلينت_فروم_ينف": "podman.client.PodmanClient.from_env",
    "بودمان_كلينت_بودمان_كلينت_فولوميس": "podman.client.PodmanClient.volumes",
    "بودمان_كلينت_بودمان_كلينت_فيرسيون": "podman.client.PodmanClient.version",
    "بودمان_كلينت_بودمان_كلينت_كوادليتس": "podman.client.PodmanClient.quadlets",
    "بودمان_كلينت_بودمان_كلينت_كونتينيرس": "podman.client.PodmanClient.containers",
    "بودمان_كلينت_بودمان_كلينت_لوجين": "podman.client.PodmanClient.login",
    "بودمان_كلينت_بودمان_كلينت_مانيفيستس": "podman.client.PodmanClient.manifests",
    "بودمان_كلينت_بودمان_كلينت_معلومات": "podman.client.PodmanClient.info",
    "بودمان_كلينت_بودمان_كلينت_نيتوركس": "podman.client.PodmanClient.networks",
    "بودمان_كلينت_بودمان_كلينت_يفينتس": "podman.client.PodmanClient.events",
    "بودمان_كلينت_بودمان_كلينت_يماجيس": "podman.client.PodmanClient.images",
    "بودمان_يرورس_بود_نوت_فاوند": "podman.errors.PodNotFound",
    "بودمان_يرورس_ريكويست_خطأ": "podman.errors.RequestError",
    "بودمان_يرورس_كونتينير_نوت_فاوند": "podman.errors.ContainerNotFound",
    "بودمان_يرورس_مانيفيست_نوت_فاوند": "podman.errors.ManifestNotFound",
    "بودمان_يرورس_نوت_فاوند_خطأ": "podman.errors.NotFoundError",
    "بودمان_يرورس_نيتورك_نوت_فاوند": "podman.errors.NetworkNotFound",
    "بودمان_يرورس_يكسيبتيونس_API_خطأ": "podman.errors.exceptions.APIError",
    "بودمان_يرورس_يكسيبتيونس_API_خطأ_هل_خطأ": "podman.errors.exceptions.APIError.is_error",
    "بودمان_يرورس_يكسيبتيونس_API_خطأ_هل_سيرفير_خطأ": "podman.errors.exceptions.APIError.is_server_error",
    "بودمان_يرورس_يكسيبتيونس_API_خطأ_هل_كلينت_خطأ": "podman.errors.exceptions.APIError.is_client_error",
    "بودمان_يرورس_يكسيبتيونس_بودمان_خطأ": "podman.errors.exceptions.PodmanError",
    "بودمان_يرورس_يكسيبتيونس_بويلد_خطأ": "podman.errors.exceptions.BuildError",
    "بودمان_يرورس_يكسيبتيونس_تدفق_بارس_خطأ": "podman.errors.exceptions.StreamParseError",
    "بودمان_يرورس_يكسيبتيونس_دوكير_استثناء": "podman.errors.exceptions.DockerException",
    "بودمان_يرورس_يكسيبتيونس_كونتينير_خطأ": "podman.errors.exceptions.ContainerError",
    "بودمان_يرورس_يكسيبتيونس_نوت_فاوند": "podman.errors.exceptions.NotFound",
    "بودمان_يرورس_يكسيبتيونس_يماج_نوت_فاوند": "podman.errors.exceptions.ImageNotFound",
    "بودمان_يرورس_يكسيبتيونس_ينفاليد_ارجومينت": "podman.errors.exceptions.InvalidArgument",
    "بودمان_يرورس_ينتيرنال_سيرفير_خطأ": "podman.errors.InternalServerError",
}

PODMAN_CONSTS = {
    "بودمان_ابي_ابي_فيرسيونس_فيرسيون": "podman.api.api_versions.VERSION",
    "بودمان_ابي_ابي_فيرسيونس_كومباتيبل_فيرسيون": "podman.api.api_versions.COMPATIBLE_VERSION",
    "بودمان_ابي_افتراضي_CHUNK_SIZE": "podman.api.DEFAULT_CHUNK_SIZE",
    "بودمان_ابي_اوتبوت_وتيلس_ستداوت": "podman.api.output_utils.STDOUT",
    "بودمان_ابي_اوتبوت_وتيلس_ستدير": "podman.api.output_utils.STDERR",
    "بودمان_ابي_اوتبوت_وتيلس_هيدير_SIZE": "podman.api.output_utils.HEADER_SIZE",
    "بودمان_ابي_سش_افتراضي_بولبلوك": "podman.api.ssh.DEFAULT_POOLBLOCK",
    "بودمان_ابي_سش_افتراضي_ريتريس": "podman.api.ssh.DEFAULT_RETRIES",
    "بودمان_ابي_فيرسيون": "podman.api.VERSION",
    "بودمان_ابي_كلينت_فيرسيون": "podman.api.client.VERSION",
    "بودمان_ابي_كلينت_كومباتيبل_فيرسيون": "podman.api.client.COMPATIBLE_VERSION",
    "بودمان_ابي_كومباتيبل_فيرسيون": "podman.api.COMPATIBLE_VERSION",
    "بودمان_ابي_ودس_افتراضي_بولبلوك": "podman.api.uds.DEFAULT_POOLBLOCK",
    "بودمان_ابي_ودس_افتراضي_بولسيز": "podman.api.uds.DEFAULT_POOLSIZE",
    "بودمان_ابي_ودس_افتراضي_ريتريس": "podman.api.uds.DEFAULT_RETRIES",
    "بودمان_يرورس_يكسيبتيونس_TYPE_تشيكينج": "podman.errors.exceptions.TYPE_CHECKING",
}

IMPORT_MODULES = ['podman', 'podman.api', 'podman.api.api_versions', 'podman.api.client', 'podman.api.http_utils', 'podman.api.output_utils', 'podman.api.parse_utils', 'podman.api.path_utils', 'podman.api.ssh', 'podman.api.tar_utils', 'podman.api.uds', 'podman.client', 'podman.errors', 'podman.errors.exceptions', 'podman.tlsconfig']
IMPORT_CHECK = r"(?<![\w.])(?:podman)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PODMAN_HELP = [
    "# podman - مكتبة podman للغة APL",
]

_PODMAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _podman_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PODMAN_CONSTS:
        return PODMAN_CONSTS[word]
    if word in PODMAN_FUNCS:
        return PODMAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PODMAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PODMAN_TOKEN.sub(_podman_replace, text)
