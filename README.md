# مكتبة podman للغة APL

مكتبة podman للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `podman`.

## التثبيت

```
عمار مكتبة تحميل podman
```

أو من داخل مشروعك:

```apl
استورد podman
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `podman`، فلازم تكون متسطبة:

```
pip install podman
```

## الكلمات اللي بتضيفها

**99 عنصراً عربياً** (الدوال: 83، الثوابت: 16).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بودمان_ابي_اوتبوت_وتيلس_ديموكس_اوتبوت` | `podman.api.output_utils.demux_output` | دالة |
| `بودمان_ابي_بارس_وتيلس_بارس_ريبوسيتوري` | `podman.api.parse_utils.parse_repository` | دالة |
| `بودمان_ابي_بارس_وتيلس_بريبار_تيميستامب` | `podman.api.parse_utils.prepare_timestamp` | دالة |
| `بودمان_ابي_بارس_وتيلس_بريبار_سيدر` | `podman.api.parse_utils.prepare_cidr` | دالة |
| `بودمان_ابي_بارس_وتيلس_تدفق_فراميس` | `podman.api.parse_utils.stream_frames` | دالة |
| `بودمان_ابي_بارس_وتيلس_تدفق_هيلبير` | `podman.api.parse_utils.stream_helper` | دالة |
| `بودمان_ابي_بارس_وتيلس_ديكود_هيدير` | `podman.api.parse_utils.decode_header` | دالة |
| `بودمان_ابي_بارس_وتيلس_فراميس` | `podman.api.parse_utils.frames` | دالة |
| `بودمان_ابي_تار_وتيلس_إنشاء_تار` | `podman.api.tar_utils.create_tar` | دالة |
| `بودمان_ابي_تار_وتيلس_بريبار_كونتينيرفيل` | `podman.api.tar_utils.prepare_containerfile` | دالة |
| `بودمان_ابي_تار_وتيلس_بريبار_كونتينيريجنور` | `podman.api.tar_utils.prepare_containerignore` | دالة |
| `بودمان_ابي_سش_SSH_ادابتير` | `podman.api.ssh.SSHAdapter` | دالة |
| `بودمان_ابي_سش_SSH_ادابتير_ينيت_بولماناجير` | `podman.api.ssh.SSHAdapter.init_poolmanager` | دالة |
| `بودمان_ابي_سش_SSH_بول_ماناجير` | `podman.api.ssh.SSHPoolManager` | دالة |
| `بودمان_ابي_سش_SSH_سوكيت` | `podman.api.ssh.SSHSocket` | دالة |
| `بودمان_ابي_سش_SSH_سوكيت_أغلق` | `podman.api.ssh.SSHSocket.close` | دالة |
| `بودمان_ابي_سش_SSH_سوكيت_ريكف` | `podman.api.ssh.SSHSocket.recv` | دالة |
| `بودمان_ابي_سش_SSH_سوكيت_سيند` | `podman.api.ssh.SSHSocket.send` | دالة |
| `بودمان_ابي_سش_SSH_سوكيت_كونيكت` | `podman.api.ssh.SSHSocket.connect` | دالة |
| `بودمان_ابي_سش_SSH_كونيكتيون` | `podman.api.ssh.SSHConnection` | دالة |
| `بودمان_ابي_سش_SSH_كونيكتيون_بول` | `podman.api.ssh.SSHConnectionPool` | دالة |
| `بودمان_ابي_سش_SSH_كونيكتيون_كونيكت` | `podman.api.ssh.SSHConnection.connect` | دالة |
| `بودمان_ابي_كلينت_API_ريسبونس` | `podman.api.client.APIResponse` | دالة |
| `بودمان_ابي_كلينت_API_ريسبونس_ريس_فور_ستاتوس` | `podman.api.client.APIResponse.raise_for_status` | دالة |
| `بودمان_ابي_كلينت_API_كلينت` | `podman.api.client.APIClient` | دالة |
| `بودمان_ابي_كلينت_API_كلينت_احذف` | `podman.api.client.APIClient.delete` | دالة |
| `بودمان_ابي_كلينت_API_كلينت_بوت` | `podman.api.client.APIClient.put` | دالة |
| `بودمان_ابي_كلينت_API_كلينت_بوست` | `podman.api.client.APIClient.post` | دالة |
| `بودمان_ابي_كلينت_API_كلينت_جلب` | `podman.api.client.APIClient.get` | دالة |
| `بودمان_ابي_كلينت_API_كلينت_رأس` | `podman.api.client.APIClient.head` | دالة |
| `بودمان_ابي_كلينت_باراميتير_ديبريكاتيون_وارنينج` | `podman.api.client.ParameterDeprecationWarning` | دالة |
| `بودمان_ابي_مسار_وتيلس_جلب_رونتيم_دير` | `podman.api.path_utils.get_runtime_dir` | دالة |
| `بودمان_ابي_مسار_وتيلس_جلب_كسدج_إعداد_هوم` | `podman.api.path_utils.get_xdg_config_home` | دالة |
| `بودمان_ابي_هتب_وتيلس_بريبار_بودي` | `podman.api.http_utils.prepare_body` | دالة |
| `بودمان_ابي_هتب_وتيلس_بريبار_فيلتيرس` | `podman.api.http_utils.prepare_filters` | دالة |
| `بودمان_ابي_هتب_وتيلس_ينكود_اوث_هيدير` | `podman.api.http_utils.encode_auth_header` | دالة |
| `بودمان_ابي_ودس_UDS_ادابتير` | `podman.api.uds.UDSAdapter` | دالة |
| `بودمان_ابي_ودس_UDS_ادابتير_ينيت_بولماناجير` | `podman.api.uds.UDSAdapter.init_poolmanager` | دالة |
| `بودمان_ابي_ودس_UDS_بول_ماناجير` | `podman.api.uds.UDSPoolManager` | دالة |
| `بودمان_ابي_ودس_UDS_سوكيت` | `podman.api.uds.UDSSocket` | دالة |
| `بودمان_ابي_ودس_UDS_سوكيت_كونيكت` | `podman.api.uds.UDSSocket.connect` | دالة |
| `بودمان_ابي_ودس_UDS_كونيكتيون` | `podman.api.uds.UDSConnection` | دالة |
| `بودمان_ابي_ودس_UDS_كونيكتيون_بول` | `podman.api.uds.UDSConnectionPool` | دالة |
| `بودمان_ابي_ودس_UDS_كونيكتيون_كونيكت` | `podman.api.uds.UDSConnection.connect` | دالة |
| `بودمان_تلسكونفيج_TLS_إعداد` | `podman.tlsconfig.TLSConfig` | دالة |
| `بودمان_تلسكونفيج_TLS_إعداد_كونفيجور_كلينت` | `podman.tlsconfig.TLSConfig.configure_client` | دالة |
| `بودمان_كلينت_بودمان_كلينت` | `podman.client.PodmanClient` | دالة |
| `بودمان_كلينت_بودمان_كلينت_أغلق` | `podman.client.PodmanClient.close` | دالة |
| `بودمان_كلينت_بودمان_كلينت_بودس` | `podman.client.PodmanClient.pods` | دالة |
| `بودمان_كلينت_بودمان_كلينت_بينج` | `podman.client.PodmanClient.ping` | دالة |
| `بودمان_كلينت_بودمان_كلينت_دف` | `podman.client.PodmanClient.df` | دالة |
| `بودمان_كلينت_بودمان_كلينت_سيستيم` | `podman.client.PodmanClient.system` | دالة |
| `بودمان_كلينت_بودمان_كلينت_سيكريتس` | `podman.client.PodmanClient.secrets` | دالة |
| `بودمان_كلينت_بودمان_كلينت_فروم_ينف` | `podman.client.PodmanClient.from_env` | دالة |
| `بودمان_كلينت_بودمان_كلينت_فولوميس` | `podman.client.PodmanClient.volumes` | دالة |
| `بودمان_كلينت_بودمان_كلينت_فيرسيون` | `podman.client.PodmanClient.version` | دالة |
| `بودمان_كلينت_بودمان_كلينت_كوادليتس` | `podman.client.PodmanClient.quadlets` | دالة |
| `بودمان_كلينت_بودمان_كلينت_كونتينيرس` | `podman.client.PodmanClient.containers` | دالة |
| `بودمان_كلينت_بودمان_كلينت_لوجين` | `podman.client.PodmanClient.login` | دالة |
| `بودمان_كلينت_بودمان_كلينت_مانيفيستس` | `podman.client.PodmanClient.manifests` | دالة |
| `بودمان_كلينت_بودمان_كلينت_معلومات` | `podman.client.PodmanClient.info` | دالة |
| `بودمان_كلينت_بودمان_كلينت_نيتوركس` | `podman.client.PodmanClient.networks` | دالة |
| `بودمان_كلينت_بودمان_كلينت_يفينتس` | `podman.client.PodmanClient.events` | دالة |
| `بودمان_كلينت_بودمان_كلينت_يماجيس` | `podman.client.PodmanClient.images` | دالة |
| `بودمان_يرورس_بود_نوت_فاوند` | `podman.errors.PodNotFound` | دالة |
| `بودمان_يرورس_ريكويست_خطأ` | `podman.errors.RequestError` | دالة |
| `بودمان_يرورس_كونتينير_نوت_فاوند` | `podman.errors.ContainerNotFound` | دالة |
| `بودمان_يرورس_مانيفيست_نوت_فاوند` | `podman.errors.ManifestNotFound` | دالة |
| `بودمان_يرورس_نوت_فاوند_خطأ` | `podman.errors.NotFoundError` | دالة |
| `بودمان_يرورس_نيتورك_نوت_فاوند` | `podman.errors.NetworkNotFound` | دالة |
| `بودمان_يرورس_يكسيبتيونس_API_خطأ` | `podman.errors.exceptions.APIError` | دالة |
| `بودمان_يرورس_يكسيبتيونس_API_خطأ_هل_خطأ` | `podman.errors.exceptions.APIError.is_error` | دالة |
| `بودمان_يرورس_يكسيبتيونس_API_خطأ_هل_سيرفير_خطأ` | `podman.errors.exceptions.APIError.is_server_error` | دالة |
| `بودمان_يرورس_يكسيبتيونس_API_خطأ_هل_كلينت_خطأ` | `podman.errors.exceptions.APIError.is_client_error` | دالة |
| `بودمان_يرورس_يكسيبتيونس_بودمان_خطأ` | `podman.errors.exceptions.PodmanError` | دالة |
| `بودمان_يرورس_يكسيبتيونس_بويلد_خطأ` | `podman.errors.exceptions.BuildError` | دالة |
| `بودمان_يرورس_يكسيبتيونس_تدفق_بارس_خطأ` | `podman.errors.exceptions.StreamParseError` | دالة |
| `بودمان_يرورس_يكسيبتيونس_دوكير_استثناء` | `podman.errors.exceptions.DockerException` | دالة |
| `بودمان_يرورس_يكسيبتيونس_كونتينير_خطأ` | `podman.errors.exceptions.ContainerError` | دالة |
| `بودمان_يرورس_يكسيبتيونس_نوت_فاوند` | `podman.errors.exceptions.NotFound` | دالة |
| `بودمان_يرورس_يكسيبتيونس_يماج_نوت_فاوند` | `podman.errors.exceptions.ImageNotFound` | دالة |
| `بودمان_يرورس_يكسيبتيونس_ينفاليد_ارجومينت` | `podman.errors.exceptions.InvalidArgument` | دالة |
| `بودمان_يرورس_ينتيرنال_سيرفير_خطأ` | `podman.errors.InternalServerError` | دالة |
| `بودمان_ابي_ابي_فيرسيونس_فيرسيون` | `podman.api.api_versions.VERSION` | ثابت |
| `بودمان_ابي_ابي_فيرسيونس_كومباتيبل_فيرسيون` | `podman.api.api_versions.COMPATIBLE_VERSION` | ثابت |
| `بودمان_ابي_افتراضي_CHUNK_SIZE` | `podman.api.DEFAULT_CHUNK_SIZE` | ثابت |
| `بودمان_ابي_اوتبوت_وتيلس_ستداوت` | `podman.api.output_utils.STDOUT` | ثابت |
| `بودمان_ابي_اوتبوت_وتيلس_ستدير` | `podman.api.output_utils.STDERR` | ثابت |
| `بودمان_ابي_اوتبوت_وتيلس_هيدير_SIZE` | `podman.api.output_utils.HEADER_SIZE` | ثابت |
| `بودمان_ابي_سش_افتراضي_بولبلوك` | `podman.api.ssh.DEFAULT_POOLBLOCK` | ثابت |
| `بودمان_ابي_سش_افتراضي_ريتريس` | `podman.api.ssh.DEFAULT_RETRIES` | ثابت |
| `بودمان_ابي_فيرسيون` | `podman.api.VERSION` | ثابت |
| `بودمان_ابي_كلينت_فيرسيون` | `podman.api.client.VERSION` | ثابت |
| `بودمان_ابي_كلينت_كومباتيبل_فيرسيون` | `podman.api.client.COMPATIBLE_VERSION` | ثابت |
| `بودمان_ابي_كومباتيبل_فيرسيون` | `podman.api.COMPATIBLE_VERSION` | ثابت |
| `بودمان_ابي_ودس_افتراضي_بولبلوك` | `podman.api.uds.DEFAULT_POOLBLOCK` | ثابت |
| `بودمان_ابي_ودس_افتراضي_بولسيز` | `podman.api.uds.DEFAULT_POOLSIZE` | ثابت |
| `بودمان_ابي_ودس_افتراضي_ريتريس` | `podman.api.uds.DEFAULT_RETRIES` | ثابت |
| `بودمان_يرورس_يكسيبتيونس_TYPE_تشيكينج` | `podman.errors.exceptions.TYPE_CHECKING` | ثابت |
