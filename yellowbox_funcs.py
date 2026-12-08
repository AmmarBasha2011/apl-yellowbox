"""مولّد تلقائياً — مكتبة yellowbox لـ APL.

مكتبة yellowbox للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية yellowbox، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YELLOWBOX_FUNCS = {
    "يلوبوكس_إعادة_محاولة_إعادة_محاولة_سبيك": "yellowbox.retry.RetrySpec",
    "يلوبوكس_إعادة_محاولة_إعادة_محاولة_سبيك_إعادة_محاولة": "yellowbox.retry.RetrySpec.retry",
    "يلوبوكس_إعادة_محاولة_إعادة_محاولة_سبيك_اريتري": "yellowbox.retry.RetrySpec.aretry",
    "يلوبوكس_سوبكلاسيس_اسينك_شغّل_ميكسين": "yellowbox.subclasses.AsyncRunMixin",
    "يلوبوكس_سوبكلاسيس_اسينك_شغّل_ميكسين_ارون": "yellowbox.subclasses.AsyncRunMixin.arun",
    "يلوبوكس_سوبكلاسيس_اسينك_شغّل_ميكسين_استارت": "yellowbox.subclasses.AsyncRunMixin.astart",
    "يلوبوكس_سوبكلاسيس_اسينك_شغّل_ميكسين_استوب": "yellowbox.subclasses.AsyncRunMixin.astop",
    "يلوبوكس_سوبكلاسيس_اسينك_شغّل_ميكسين_سيرفيك_اسم": "yellowbox.subclasses.AsyncRunMixin.service_name",
    "يلوبوكس_سوبكلاسيس_سينجل_كونتينير_سيرفيك": "yellowbox.subclasses.SingleContainerService",
    "يلوبوكس_سوبكلاسيس_سينجل_يندبوينت_سيرفيك": "yellowbox.subclasses.SingleEndpointService",
    "يلوبوكس_سوبكلاسيس_سينجل_يندبوينت_سيرفيك_ديسكونيكت": "yellowbox.subclasses.SingleEndpointService.disconnect",
    "يلوبوكس_سوبكلاسيس_سينجل_يندبوينت_سيرفيك_كونيكت": "yellowbox.subclasses.SingleEndpointService.connect",
    "يلوبوكس_سوبكلاسيس_شغّل_ميكسين": "yellowbox.subclasses.RunMixin",
    "يلوبوكس_سوبكلاسيس_شغّل_ميكسين_سيرفيك_اسم": "yellowbox.subclasses.RunMixin.service_name",
    "يلوبوكس_سوبكلاسيس_شغّل_ميكسين_شغّل": "yellowbox.subclasses.RunMixin.run",
    "يلوبوكس_سوبكلاسيس_كونتينير_سيرفيك": "yellowbox.subclasses.ContainerService",
    "يلوبوكس_سوبكلاسيس_كونتينير_سيرفيك_إيقاف": "yellowbox.subclasses.ContainerService.stop",
    "يلوبوكس_سوبكلاسيس_كونتينير_سيرفيك_بدء": "yellowbox.subclasses.ContainerService.start",
    "يلوبوكس_سوبكلاسيس_كونتينير_سيرفيك_ديسكونيكت": "yellowbox.subclasses.ContainerService.disconnect",
    "يلوبوكس_سوبكلاسيس_كونتينير_سيرفيك_كونيكت": "yellowbox.subclasses.ContainerService.connect",
    "يلوبوكس_سوبكلاسيس_كونتينير_سيرفيك_هل_اليف": "yellowbox.subclasses.ContainerService.is_alive",
    "يلوبوكس_سيرفيك_يلو_سيرفيك": "yellowbox.service.YellowService",
    "يلوبوكس_سيرفيك_يلو_سيرفيك_إيقاف": "yellowbox.service.YellowService.stop",
    "يلوبوكس_سيرفيك_يلو_سيرفيك_بدء": "yellowbox.service.YellowService.start",
    "يلوبوكس_سيرفيك_يلو_سيرفيك_هل_اليف": "yellowbox.service.YellowService.is_alive",
    "يلوبوكس_كلينتس_افتح_دوكير_كلينت": "yellowbox.clients.open_docker_client",
    "يلوبوكس_كونتينيرس_إنشاء_اند_بول": "yellowbox.containers.create_and_pull",
    "يلوبوكس_كونتينيرس_إنشاء_اند_بول_ويث_ديفاولتس": "yellowbox.containers.create_and_pull_with_defaults",
    "يلوبوكس_كونتينيرس_جلب_الياسيس": "yellowbox.containers.get_aliases",
    "يلوبوكس_كونتينيرس_جلب_بورتس": "yellowbox.containers.get_ports",
    "يلوبوكس_كونتينيرس_دونلود_ملف": "yellowbox.containers.download_file",
    "يلوبوكس_كونتينيرس_ريموفينج": "yellowbox.containers.removing",
    "يلوبوكس_كونتينيرس_ساف_كونتينير_كريتور": "yellowbox.containers.SafeContainerCreator",
    "يلوبوكس_كونتينيرس_ساف_كونتينير_كريتور_إنشاء_اند_بول": "yellowbox.containers.SafeContainerCreator.create_and_pull",
    "يلوبوكس_كونتينيرس_شورت_يد": "yellowbox.containers.short_id",
    "يلوبوكس_كونتينيرس_كيلينج": "yellowbox.containers.killing",
    "يلوبوكس_كونتينيرس_هل_اليف": "yellowbox.containers.is_alive",
    "يلوبوكس_كونتينيرس_هل_ريموفيد": "yellowbox.containers.is_removed",
    "يلوبوكس_كونتينيرس_وبلود_ملف": "yellowbox.containers.upload_file",
    "يلوبوكس_نيتوركس_انونيماوس_نيتورك": "yellowbox.networks.anonymous_network",
    "يلوبوكس_نيتوركس_تيمب_نيتورك": "yellowbox.networks.temp_network",
    "يلوبوكس_نيتوركس_ديسكونيكتينج": "yellowbox.networks.disconnecting",
    "يلوبوكس_نيتوركس_كونيكت": "yellowbox.networks.connect",
    "يلوبوكس_وتيلس_جلب_فري_بورت": "yellowbox.utils.get_free_port",
    "يلوبوكس_وتيلس_حدّث_دوكير_يكسبوس_هوست": "yellowbox.utils.update_docker_expose_host",
    "يلوبوكس_يكستراس_ازور_ستوراج_ازوريت_سيرفيك": "yellowbox.extras.azure_storage.AzuriteService",
    "يلوبوكس_يكستراس_ازور_ستوراج_ازوريت_سيرفيك_إيقاف": "yellowbox.extras.azure_storage.AzuriteService.stop",
    "يلوبوكس_يكستراس_ازور_ستوراج_ازوريت_سيرفيك_استارت": "yellowbox.extras.azure_storage.AzuriteService.astart",
    "يلوبوكس_يكستراس_ازور_ستوراج_ازوريت_سيرفيك_بدء": "yellowbox.extras.azure_storage.AzuriteService.start",
    "يلوبوكس_يكستراس_ازور_ستوراج_ازوريت_سيرفيك_كلينت_بورت": "yellowbox.extras.azure_storage.AzuriteService.client_port",
    "يلوبوكس_يكستراس_ازور_ستوراج_ازوريت_سيرفيك_كونيكت": "yellowbox.extras.azure_storage.AzuriteService.connect",
    "يلوبوكس_يكستراس_ريديس_ألحق_حالة": "yellowbox.extras.redis.append_state",
    "يلوبوكس_يكستراس_ريديس_ريديس_سيرفيك": "yellowbox.extras.redis.RedisService",
    "يلوبوكس_يكستراس_ريديس_ريديس_سيرفيك_استارت": "yellowbox.extras.redis.RedisService.astart",
    "يلوبوكس_يكستراس_ريديس_ريديس_سيرفيك_بدء": "yellowbox.extras.redis.RedisService.start",
    "يلوبوكس_يكستراس_ريديس_ريديس_سيرفيك_ريسيت_حالة": "yellowbox.extras.redis.RedisService.reset_state",
    "يلوبوكس_يكستراس_ريديس_ريديس_سيرفيك_ضبط_حالة": "yellowbox.extras.redis.RedisService.set_state",
    "يلوبوكس_يكستراس_ريديس_ريديس_سيرفيك_ضبط_ردب": "yellowbox.extras.redis.RedisService.set_rdb",
    "يلوبوكس_يكستراس_ريديس_ريديس_سيرفيك_كلينت": "yellowbox.extras.redis.RedisService.client",
    "يلوبوكس_يكستراس_ريديس_ريديس_سيرفيك_كلينت_بورت": "yellowbox.extras.redis.RedisService.client_port",
    "يلوبوكس_يكستراس_فاك_جكس_فاك_جوجل_كلاود_ستوراج": "yellowbox.extras.fake_gcs.FakeGoogleCloudStorage",
    "يلوبوكس_يكستراس_فاك_جكس_فاك_جوجل_كلاود_ستوراج_إنشاء_بوكيت": "yellowbox.extras.fake_gcs.FakeGoogleCloudStorage.create_bucket",
    "يلوبوكس_يكستراس_فاك_جكس_فاك_جوجل_كلاود_ستوراج_احذف_بوكيت": "yellowbox.extras.fake_gcs.FakeGoogleCloudStorage.delete_bucket",
    "يلوبوكس_يكستراس_فاك_جكس_فاك_جوجل_كلاود_ستوراج_استارت": "yellowbox.extras.fake_gcs.FakeGoogleCloudStorage.astart",
    "يلوبوكس_يكستراس_فاك_جكس_فاك_جوجل_كلاود_ستوراج_امسح_بوكيت": "yellowbox.extras.fake_gcs.FakeGoogleCloudStorage.clear_bucket",
    "يلوبوكس_يكستراس_فاك_جكس_فاك_جوجل_كلاود_ستوراج_باتش_جكلاود_يو": "yellowbox.extras.fake_gcs.FakeGoogleCloudStorage.patch_gcloud_aio",
    "يلوبوكس_يكستراس_فاك_جكس_فاك_جوجل_كلاود_ستوراج_بدء": "yellowbox.extras.fake_gcs.FakeGoogleCloudStorage.start",
    "يلوبوكس_يكستراس_فاك_جكس_فاك_جوجل_كلاود_ستوراج_كلينت_بورت": "yellowbox.extras.fake_gcs.FakeGoogleCloudStorage.client_port",
    "يلوبوكس_يكستراس_فاك_جكس_فاك_جوجل_كلاود_ستوراج_كونتينير_ورل": "yellowbox.extras.fake_gcs.FakeGoogleCloudStorage.container_url",
    "يلوبوكس_يكستراس_فاك_جكس_فاك_جوجل_كلاود_ستوراج_لوكال_ورل": "yellowbox.extras.fake_gcs.FakeGoogleCloudStorage.local_url",
    "يلوبوكس_يكستراس_فاك_جكس_فاك_جوجل_كلاود_ستوراج_هوست_ورل": "yellowbox.extras.fake_gcs.FakeGoogleCloudStorage.host_url",
    "يلوبوكس_يكستراس_لوجستاش_فاك_لوجستاش_سيرفيك": "yellowbox.extras.logstash.FakeLogstashService",
    "يلوبوكس_يكستراس_لوجستاش_فاك_لوجستاش_سيرفيك_إيقاف": "yellowbox.extras.logstash.FakeLogstashService.stop",
    "يلوبوكس_يكستراس_لوجستاش_فاك_لوجستاش_سيرفيك_اسيرت_لوجس": "yellowbox.extras.logstash.FakeLogstashService.assert_logs",
    "يلوبوكس_يكستراس_لوجستاش_فاك_لوجستاش_سيرفيك_اسيرت_نو_لوجس": "yellowbox.extras.logstash.FakeLogstashService.assert_no_logs",
    "يلوبوكس_يكستراس_لوجستاش_فاك_لوجستاش_سيرفيك_بدء": "yellowbox.extras.logstash.FakeLogstashService.start",
    "يلوبوكس_يكستراس_لوجستاش_فاك_لوجستاش_سيرفيك_صفّي_ريكوردس": "yellowbox.extras.logstash.FakeLogstashService.filter_records",
    "يلوبوكس_يكستراس_لوجستاش_فاك_لوجستاش_سيرفيك_هل_اليف": "yellowbox.extras.logstash.FakeLogstashService.is_alive",
    "يلوبوكس_يكستراس_ويبسيرفير_ريكويست_كابتور_سكوب_يكسبيكتاتيون": "yellowbox.extras.webserver.request_capture.ScopeExpectation",
    "يلوبوكس_يكستراس_ويبسيرفير_ريكويست_كابتور_سكوب_يكسبيكتاتيون_سكوب_ميسماتش_ريسونس": "yellowbox.extras.webserver.request_capture.ScopeExpectation.scope_mismatch_reasons",
    "يلوبوكس_يكستراس_ويبسيرفير_كلاس_يندبوينت_HTTP_يندبوينت_تيمبلات": "yellowbox.extras.webserver.class_endpoint.HTTPEndpointTemplate",
    "يلوبوكس_يكستراس_ويبسيرفير_كلاس_يندبوينت_HTTP_يندبوينت_تيمبلات_كونستروكتور": "yellowbox.extras.webserver.class_endpoint.HTTPEndpointTemplate.constructor",
    "يلوبوكس_يكستراس_ويبسيرفير_كلاس_يندبوينت_WS_يندبوينت_تيمبلات": "yellowbox.extras.webserver.class_endpoint.WSEndpointTemplate",
    "يلوبوكس_يكستراس_ويبسيرفير_كلاس_يندبوينت_WS_يندبوينت_تيمبلات_كونستروكتور": "yellowbox.extras.webserver.class_endpoint.WSEndpointTemplate.constructor",
    "يلوبوكس_يكستراس_ويبسيرفير_كلاس_يندبوينت_كلاس_هتب_يندبوينت": "yellowbox.extras.webserver.class_endpoint.class_http_endpoint",
    "يلوبوكس_يكستراس_ويبسيرفير_كلاس_يندبوينت_كلاس_وس_يندبوينت": "yellowbox.extras.webserver.class_endpoint.class_ws_endpoint",
    "يلوبوكس_يكستراس_ويبسيرفير_كلاس_يندبوينت_يندبوينت_تيمبلات": "yellowbox.extras.webserver.class_endpoint.EndpointTemplate",
    "يلوبوكس_يكستراس_ويبسيرفير_كلاس_يندبوينت_يندبوينت_تيمبلات_كونستروكت": "yellowbox.extras.webserver.class_endpoint.EndpointTemplate.construct",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور": "yellowbox.extras.webserver.http_request_capture.BodyValidator",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_جسون": "yellowbox.extras.webserver.http_request_capture.BodyValidatorJson",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_جسون_ريبر_طبّق": "yellowbox.extras.webserver.http_request_capture.BodyValidatorJson.repr_map",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_جسون_سوبماب": "yellowbox.extras.webserver.http_request_capture.BodyValidatorJsonSubmap",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_جسون_سوبماب_ريبر_طبّق": "yellowbox.extras.webserver.http_request_capture.BodyValidatorJsonSubmap.repr_map",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_جسون_سوبماب_فاليدات": "yellowbox.extras.webserver.http_request_capture.BodyValidatorJsonSubmap.validate",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_جسون_فاليدات": "yellowbox.extras.webserver.http_request_capture.BodyValidatorJson.validate",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_ريبر_طبّق": "yellowbox.extras.webserver.http_request_capture.BodyValidator.repr_map",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_فاليدات": "yellowbox.extras.webserver.http_request_capture.BodyValidator.validate",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_كوستوم": "yellowbox.extras.webserver.http_request_capture.BodyValidatorCustom",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_كوستوم_2": "yellowbox.extras.webserver.http_request_capture.BodyValidatorCustom2",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_كوستوم_2_ريبر_طبّق": "yellowbox.extras.webserver.http_request_capture.BodyValidatorCustom2.repr_map",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_كوستوم_2_فاليدات": "yellowbox.extras.webserver.http_request_capture.BodyValidatorCustom2.validate",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_كوستوم_ريبر_طبّق": "yellowbox.extras.webserver.http_request_capture.BodyValidatorCustom.repr_map",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_كوستوم_فاليدات": "yellowbox.extras.webserver.http_request_capture.BodyValidatorCustom.validate",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_كونتينت": "yellowbox.extras.webserver.http_request_capture.BodyValidatorContent",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_كونتينت_ريبر_طبّق": "yellowbox.extras.webserver.http_request_capture.BodyValidatorContent.repr_map",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_كونتينت_فاليدات": "yellowbox.extras.webserver.http_request_capture.BodyValidatorContent.validate",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_نص": "yellowbox.extras.webserver.http_request_capture.BodyValidatorText",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_نص_ريبر_طبّق": "yellowbox.extras.webserver.http_request_capture.BodyValidatorText.repr_map",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_نص_فاليدات": "yellowbox.extras.webserver.http_request_capture.BodyValidatorText.validate",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_ريكورديد_HTTP_ريكويست": "yellowbox.extras.webserver.http_request_capture.RecordedHTTPRequest",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_ريكورديد_HTTP_ريكويست_جسون": "yellowbox.extras.webserver.http_request_capture.RecordedHTTPRequest.json",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_ريكورديد_HTTP_ريكويست_فروم_ريكويست": "yellowbox.extras.webserver.http_request_capture.RecordedHTTPRequest.from_request",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_ريكورديد_HTTP_ريكويست_نص": "yellowbox.extras.webserver.http_request_capture.RecordedHTTPRequest.text",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_ريكورديد_HTTP_ريكويستس": "yellowbox.extras.webserver.http_request_capture.RecordedHTTPRequests",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_ريكورديد_HTTP_ريكويستس_اسيرت_أي_ريكويست": "yellowbox.extras.webserver.http_request_capture.RecordedHTTPRequests.assert_any_request",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_ريكورديد_HTTP_ريكويستس_اسيرت_ريكويستيد": "yellowbox.extras.webserver.http_request_capture.RecordedHTTPRequests.assert_requested",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_ريكورديد_HTTP_ريكويستس_اسيرت_ريكويستيد_ونك": "yellowbox.extras.webserver.http_request_capture.RecordedHTTPRequests.assert_requested_once",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_ريكورديد_HTTP_ريكويستس_اسيرت_ريكويستيد_ونك_ويث": "yellowbox.extras.webserver.http_request_capture.RecordedHTTPRequests.assert_requested_once_with",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_ريكورديد_HTTP_ريكويستس_اسيرت_ريكويستيد_ويث": "yellowbox.extras.webserver.http_request_capture.RecordedHTTPRequests.assert_requested_with",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_ريكورديد_HTTP_ريكويستس_اسيرت_نوت_ريكويستيد": "yellowbox.extras.webserver.http_request_capture.RecordedHTTPRequests.assert_not_requested",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_ريكورديد_HTTP_ريكويستس_اسيرت_يملك_ريكويستس": "yellowbox.extras.webserver.http_request_capture.RecordedHTTPRequests.assert_has_requests",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_يكسبيكتيد_HTTP_ريكويست": "yellowbox.extras.webserver.http_request_capture.ExpectedHTTPRequest",
    "يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_يكسبيكتيد_HTTP_ريكويست_مطابقات": "yellowbox.extras.webserver.http_request_capture.ExpectedHTTPRequest.matches",
    "يلوبوكس_يكستراس_ويبسيرفير_وتيل_تكرار_سيد_يفيكتس": "yellowbox.extras.webserver.util.iter_side_effects",
    "يلوبوكس_يكستراس_ويبسيرفير_وتيل_ريسون_هل_ني": "yellowbox.extras.webserver.util.reason_is_ne",
    "يلوبوكس_يكستراس_ويبسيرفير_وتيل_فيربوس_هتب_سيد_يفيكت": "yellowbox.extras.webserver.util.verbose_http_side_effect",
    "يلوبوكس_يكستراس_ويبسيرفير_وتيل_لوير_مفاتيح": "yellowbox.extras.webserver.util.lower_keys",
    "يلوبوكس_يكستراس_ويبسيرفير_وتيل_ميسماتش_ريسون": "yellowbox.extras.webserver.util.MismatchReason",
    "يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_ريكورديد_WS_ترانسكريبت": "yellowbox.extras.webserver.ws_request_capture.RecordedWSTranscript",
    "يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_ريكورديد_WS_ترانسكريبت_فروم_كونيكتيون": "yellowbox.extras.webserver.ws_request_capture.RecordedWSTranscript.from_connection",
    "يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_ريكورديد_WS_ترانسكريبتس": "yellowbox.extras.webserver.ws_request_capture.RecordedWSTranscripts",
    "يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_ريكورديد_WS_ترانسكريبتس_اسيرت_أي_ريكويست": "yellowbox.extras.webserver.ws_request_capture.RecordedWSTranscripts.assert_any_request",
    "يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_ريكورديد_WS_ترانسكريبتس_اسيرت_ريكويستيد": "yellowbox.extras.webserver.ws_request_capture.RecordedWSTranscripts.assert_requested",
    "يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_ريكورديد_WS_ترانسكريبتس_اسيرت_ريكويستيد_ونك": "yellowbox.extras.webserver.ws_request_capture.RecordedWSTranscripts.assert_requested_once",
    "يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_ريكورديد_WS_ترانسكريبتس_اسيرت_ريكويستيد_ونك_ويث": "yellowbox.extras.webserver.ws_request_capture.RecordedWSTranscripts.assert_requested_once_with",
    "يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_ريكورديد_WS_ترانسكريبتس_اسيرت_ريكويستيد_ويث": "yellowbox.extras.webserver.ws_request_capture.RecordedWSTranscripts.assert_requested_with",
    "يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_ريكورديد_WS_ترانسكريبتس_اسيرت_نوت_ريكويستيد": "yellowbox.extras.webserver.ws_request_capture.RecordedWSTranscripts.assert_not_requested",
    "يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_ريكورديد_WS_ميساج": "yellowbox.extras.webserver.ws_request_capture.RecordedWSMessage",
    "يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_ريكوردير_يندبوينت": "yellowbox.extras.webserver.ws_request_capture.RecorderEndpoint",
    "يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_سيندير": "yellowbox.extras.webserver.ws_request_capture.Sender",
    "يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_ويب_سوكيت_ريكوردير": "yellowbox.extras.webserver.ws_request_capture.WebSocketRecorder",
    "يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_ويب_سوكيت_ريكوردير_ريسيف": "yellowbox.extras.webserver.ws_request_capture.WebSocketRecorder.receive",
    "يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_ويب_سوكيت_ريكوردير_سيند": "yellowbox.extras.webserver.ws_request_capture.WebSocketRecorder.send",
    "يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_يكسبيكتيد_WS_ترانسكريبت": "yellowbox.extras.webserver.ws_request_capture.ExpectedWSTranscript",
    "يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_يكسبيكتيد_WS_ترانسكريبت_مطابقات": "yellowbox.extras.webserver.ws_request_capture.ExpectedWSTranscript.matches",
    "يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_يكسبيكتيد_WS_ميساج": "yellowbox.extras.webserver.ws_request_capture.ExpectedWSMessage",
    "يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_يكسبيكتيد_WS_ميساج_مطابقات": "yellowbox.extras.webserver.ws_request_capture.ExpectedWSMessage.matches",
    "يلوبوكس_يكستراس_ويبسيرفير_ويبسيرفير_هاندلير_خطأ": "yellowbox.extras.webserver.webserver.HandlerError",
    "يلوبوكس_يكستراس_ويبسيرفير_ويبسيرفير_ويب_سيرفير": "yellowbox.extras.webserver.webserver.WebServer",
    "يلوبوكس_يكستراس_ويبسيرفير_ويبسيرفير_ويب_سيرفير_أضف_هتب_يندبوينت": "yellowbox.extras.webserver.webserver.WebServer.add_http_endpoint",
    "يلوبوكس_يكستراس_ويبسيرفير_ويبسيرفير_ويب_سيرفير_أضف_وس_يندبوينت": "yellowbox.extras.webserver.webserver.WebServer.add_ws_endpoint",
    "يلوبوكس_يكستراس_ويبسيرفير_ويبسيرفير_ويب_سيرفير_إيقاف": "yellowbox.extras.webserver.webserver.WebServer.stop",
    "يلوبوكس_يكستراس_ويبسيرفير_ويبسيرفير_ويب_سيرفير_احذف_هتب_يندبوينت": "yellowbox.extras.webserver.webserver.WebServer.remove_http_endpoint",
    "يلوبوكس_يكستراس_ويبسيرفير_ويبسيرفير_ويب_سيرفير_احذف_وس_يندبوينت": "yellowbox.extras.webserver.webserver.WebServer.remove_ws_endpoint",
    "يلوبوكس_يكستراس_ويبسيرفير_ويبسيرفير_ويب_سيرفير_باتش_هتب_يندبوينت": "yellowbox.extras.webserver.webserver.WebServer.patch_http_endpoint",
    "يلوبوكس_يكستراس_ويبسيرفير_ويبسيرفير_ويب_سيرفير_باتش_وس_يندبوينت": "yellowbox.extras.webserver.webserver.WebServer.patch_ws_endpoint",
    "يلوبوكس_يكستراس_ويبسيرفير_ويبسيرفير_ويب_سيرفير_بدء": "yellowbox.extras.webserver.webserver.WebServer.start",
    "يلوبوكس_يكستراس_ويبسيرفير_ويبسيرفير_ويب_سيرفير_ريس_فروم_بيندينج": "yellowbox.extras.webserver.webserver.WebServer.raise_from_pending",
    "يلوبوكس_يكستراس_ويبسيرفير_ويبسيرفير_ويب_سيرفير_كونتينير_ورل": "yellowbox.extras.webserver.webserver.WebServer.container_url",
    "يلوبوكس_يكستراس_ويبسيرفير_ويبسيرفير_ويب_سيرفير_لوكال_ورل": "yellowbox.extras.webserver.webserver.WebServer.local_url",
    "يلوبوكس_يكستراس_ويبسيرفير_ويبسيرفير_ويب_سيرفير_هل_اليف": "yellowbox.extras.webserver.webserver.WebServer.is_alive",
    "يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_بيند_سيد_يفيكت": "yellowbox.extras.webserver.endpoints.bind_side_effect",
    "يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_موك_HTTP_يندبوينت": "yellowbox.extras.webserver.endpoints.MockHTTPEndpoint",
    "يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_موك_HTTP_يندبوينت_باتش": "yellowbox.extras.webserver.endpoints.MockHTTPEndpoint.patch",
    "يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_موك_HTTP_يندبوينت_جلب": "yellowbox.extras.webserver.endpoints.MockHTTPEndpoint.get",
    "يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_موك_HTTP_يندبوينت_راوت": "yellowbox.extras.webserver.endpoints.MockHTTPEndpoint.route",
    "يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_موك_HTTP_يندبوينت_كابتور_كالس": "yellowbox.extras.webserver.endpoints.MockHTTPEndpoint.capture_calls",
    "يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_موك_WS_يندبوينت": "yellowbox.extras.webserver.endpoints.MockWSEndpoint",
    "يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_موك_WS_يندبوينت_باتش": "yellowbox.extras.webserver.endpoints.MockWSEndpoint.patch",
    "يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_موك_WS_يندبوينت_جلب": "yellowbox.extras.webserver.endpoints.MockWSEndpoint.get",
    "يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_موك_WS_يندبوينت_كابتور_كالس": "yellowbox.extras.webserver.endpoints.MockWSEndpoint.capture_calls",
    "يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_هتب_يندبوينت": "yellowbox.extras.webserver.endpoints.http_endpoint",
    "يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_وس_يندبوينت": "yellowbox.extras.webserver.endpoints.ws_endpoint",
    "يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_يندبوينت_باتش": "yellowbox.extras.webserver.endpoints.EndpointPatch",
    "يلوبوكس_يماج_بويلد_اسينك_بويلد_يماج": "yellowbox.image_build.async_build_image",
    "يلوبوكس_يماج_بويلد_بويلد_يماج": "yellowbox.image_build.build_image",
    "يلوبوكس_يماج_بويلد_دوكيرفيل_بارس_خطأ": "yellowbox.image_build.DockerfileParseError",
}

YELLOWBOX_CONSTS = {
    "يلوبوكس_وتيلس_AF_INET": "yellowbox.utils.AF_INET",
    "يلوبوكس_وتيلس_SOCK_تدفق": "yellowbox.utils.SOCK_STREAM",
    "يلوبوكس_وتيلس_SOL_سوكيت": "yellowbox.utils.SOL_SOCKET",
    "يلوبوكس_وتيلس_SO_ريوسيدر": "yellowbox.utils.SO_REUSEADDR",
    "يلوبوكس_وتيلس_دوكير_يكسبوس_HOST": "yellowbox.utils.DOCKER_EXPOSE_HOST",
    "يلوبوكس_يكستراس_ازور_ستوراج_BLOB_ستوراج_افتراضي_PORT": "yellowbox.extras.azure_storage.BLOB_STORAGE_DEFAULT_PORT",
    "يلوبوكس_يكستراس_ازور_ستوراج_افتراضي_اكاونت_KEY": "yellowbox.extras.azure_storage.DEFAULT_ACCOUNT_KEY",
    "يلوبوكس_يكستراس_ازور_ستوراج_افتراضي_اكاونت_NAME": "yellowbox.extras.azure_storage.DEFAULT_ACCOUNT_NAME",
    "يلوبوكس_يكستراس_ازور_ستوراج_دوكير_يكسبوس_HOST": "yellowbox.extras.azure_storage.DOCKER_EXPOSE_HOST",
    "يلوبوكس_يكستراس_ريديس_REDIS_افتراضي_PORT": "yellowbox.extras.redis.REDIS_DEFAULT_PORT",
    "يلوبوكس_يكستراس_ريديس_افتراضي_RDB_PATH": "yellowbox.extras.redis.DEFAULT_RDB_PATH",
    "يلوبوكس_يكستراس_ريديس_دوكير_يكسبوس_HOST": "yellowbox.extras.redis.DOCKER_EXPOSE_HOST",
    "يلوبوكس_يكستراس_فاك_جكس_FAKE_GCS_افتراضي_PORT": "yellowbox.extras.fake_gcs.FAKE_GCS_DEFAULT_PORT",
    "يلوبوكس_يكستراس_فاك_جكس_دوكير_يكسبوس_HOST": "yellowbox.extras.fake_gcs.DOCKER_EXPOSE_HOST",
    "يلوبوكس_يكستراس_ويبسيرفير_كلاس_يندبوينت_TYPE_تشيكينج": "yellowbox.extras.webserver.class_endpoint.TYPE_CHECKING",
    "يلوبوكس_يكستراس_ويبسيرفير_وتيل_TYPE_تشيكينج": "yellowbox.extras.webserver.util.TYPE_CHECKING",
    "يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_HTTP_500_ينتيرنال_سيرفير_ERROR": "yellowbox.extras.webserver.endpoints.HTTP_500_INTERNAL_SERVER_ERROR",
    "يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_TYPE_تشيكينج": "yellowbox.extras.webserver.endpoints.TYPE_CHECKING",
    "يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_WS_1011_ينتيرنال_ERROR": "yellowbox.extras.webserver.endpoints.WS_1011_INTERNAL_ERROR",
}

IMPORT_MODULES = ['yellowbox', 'yellowbox.clients', 'yellowbox.containers', 'yellowbox.extras.azure_storage', 'yellowbox.extras.fake_gcs', 'yellowbox.extras.logstash', 'yellowbox.extras.redis', 'yellowbox.extras.webserver.class_endpoint', 'yellowbox.extras.webserver.endpoints', 'yellowbox.extras.webserver.http_request_capture', 'yellowbox.extras.webserver.request_capture', 'yellowbox.extras.webserver.util', 'yellowbox.extras.webserver.webserver', 'yellowbox.extras.webserver.ws_request_capture', 'yellowbox.image_build', 'yellowbox.networks', 'yellowbox.retry', 'yellowbox.service', 'yellowbox.subclasses', 'yellowbox.utils']
IMPORT_CHECK = r"(?<![\w.])(?:yellowbox)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YELLOWBOX_HELP = [
    "# yellowbox - مكتبة yellowbox للغة APL",
]

_YELLOWBOX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _yellowbox_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YELLOWBOX_CONSTS:
        return YELLOWBOX_CONSTS[word]
    if word in YELLOWBOX_FUNCS:
        return YELLOWBOX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YELLOWBOX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YELLOWBOX_TOKEN.sub(_yellowbox_replace, text)
