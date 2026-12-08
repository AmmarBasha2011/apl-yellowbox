# مكتبة yellowbox للغة APL

مكتبة yellowbox للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `yellowbox`.

## التثبيت

```
عمار مكتبة تحميل yellowbox
```

أو من داخل مشروعك:

```apl
استورد yellowbox
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `yellowbox`، فلازم تكون متسطبة:

```
pip install yellowbox
```

## الكلمات اللي بتضيفها

**196 عنصراً عربياً** (الدوال: 177، الثوابت: 19).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يلوبوكس_إعادة_محاولة_إعادة_محاولة_سبيك` | `yellowbox.retry.RetrySpec` | دالة |
| `يلوبوكس_إعادة_محاولة_إعادة_محاولة_سبيك_إعادة_محاولة` | `yellowbox.retry.RetrySpec.retry` | دالة |
| `يلوبوكس_إعادة_محاولة_إعادة_محاولة_سبيك_اريتري` | `yellowbox.retry.RetrySpec.aretry` | دالة |
| `يلوبوكس_سوبكلاسيس_اسينك_شغّل_ميكسين` | `yellowbox.subclasses.AsyncRunMixin` | دالة |
| `يلوبوكس_سوبكلاسيس_اسينك_شغّل_ميكسين_ارون` | `yellowbox.subclasses.AsyncRunMixin.arun` | دالة |
| `يلوبوكس_سوبكلاسيس_اسينك_شغّل_ميكسين_استارت` | `yellowbox.subclasses.AsyncRunMixin.astart` | دالة |
| `يلوبوكس_سوبكلاسيس_اسينك_شغّل_ميكسين_استوب` | `yellowbox.subclasses.AsyncRunMixin.astop` | دالة |
| `يلوبوكس_سوبكلاسيس_اسينك_شغّل_ميكسين_سيرفيك_اسم` | `yellowbox.subclasses.AsyncRunMixin.service_name` | دالة |
| `يلوبوكس_سوبكلاسيس_سينجل_كونتينير_سيرفيك` | `yellowbox.subclasses.SingleContainerService` | دالة |
| `يلوبوكس_سوبكلاسيس_سينجل_يندبوينت_سيرفيك` | `yellowbox.subclasses.SingleEndpointService` | دالة |
| `يلوبوكس_سوبكلاسيس_سينجل_يندبوينت_سيرفيك_ديسكونيكت` | `yellowbox.subclasses.SingleEndpointService.disconnect` | دالة |
| `يلوبوكس_سوبكلاسيس_سينجل_يندبوينت_سيرفيك_كونيكت` | `yellowbox.subclasses.SingleEndpointService.connect` | دالة |
| `يلوبوكس_سوبكلاسيس_شغّل_ميكسين` | `yellowbox.subclasses.RunMixin` | دالة |
| `يلوبوكس_سوبكلاسيس_شغّل_ميكسين_سيرفيك_اسم` | `yellowbox.subclasses.RunMixin.service_name` | دالة |
| `يلوبوكس_سوبكلاسيس_شغّل_ميكسين_شغّل` | `yellowbox.subclasses.RunMixin.run` | دالة |
| `يلوبوكس_سوبكلاسيس_كونتينير_سيرفيك` | `yellowbox.subclasses.ContainerService` | دالة |
| `يلوبوكس_سوبكلاسيس_كونتينير_سيرفيك_إيقاف` | `yellowbox.subclasses.ContainerService.stop` | دالة |
| `يلوبوكس_سوبكلاسيس_كونتينير_سيرفيك_بدء` | `yellowbox.subclasses.ContainerService.start` | دالة |
| `يلوبوكس_سوبكلاسيس_كونتينير_سيرفيك_ديسكونيكت` | `yellowbox.subclasses.ContainerService.disconnect` | دالة |
| `يلوبوكس_سوبكلاسيس_كونتينير_سيرفيك_كونيكت` | `yellowbox.subclasses.ContainerService.connect` | دالة |
| `يلوبوكس_سوبكلاسيس_كونتينير_سيرفيك_هل_اليف` | `yellowbox.subclasses.ContainerService.is_alive` | دالة |
| `يلوبوكس_سيرفيك_يلو_سيرفيك` | `yellowbox.service.YellowService` | دالة |
| `يلوبوكس_سيرفيك_يلو_سيرفيك_إيقاف` | `yellowbox.service.YellowService.stop` | دالة |
| `يلوبوكس_سيرفيك_يلو_سيرفيك_بدء` | `yellowbox.service.YellowService.start` | دالة |
| `يلوبوكس_سيرفيك_يلو_سيرفيك_هل_اليف` | `yellowbox.service.YellowService.is_alive` | دالة |
| `يلوبوكس_كلينتس_افتح_دوكير_كلينت` | `yellowbox.clients.open_docker_client` | دالة |
| `يلوبوكس_كونتينيرس_إنشاء_اند_بول` | `yellowbox.containers.create_and_pull` | دالة |
| `يلوبوكس_كونتينيرس_إنشاء_اند_بول_ويث_ديفاولتس` | `yellowbox.containers.create_and_pull_with_defaults` | دالة |
| `يلوبوكس_كونتينيرس_جلب_الياسيس` | `yellowbox.containers.get_aliases` | دالة |
| `يلوبوكس_كونتينيرس_جلب_بورتس` | `yellowbox.containers.get_ports` | دالة |
| `يلوبوكس_كونتينيرس_دونلود_ملف` | `yellowbox.containers.download_file` | دالة |
| `يلوبوكس_كونتينيرس_ريموفينج` | `yellowbox.containers.removing` | دالة |
| `يلوبوكس_كونتينيرس_ساف_كونتينير_كريتور` | `yellowbox.containers.SafeContainerCreator` | دالة |
| `يلوبوكس_كونتينيرس_ساف_كونتينير_كريتور_إنشاء_اند_بول` | `yellowbox.containers.SafeContainerCreator.create_and_pull` | دالة |
| `يلوبوكس_كونتينيرس_شورت_يد` | `yellowbox.containers.short_id` | دالة |
| `يلوبوكس_كونتينيرس_كيلينج` | `yellowbox.containers.killing` | دالة |
| `يلوبوكس_كونتينيرس_هل_اليف` | `yellowbox.containers.is_alive` | دالة |
| `يلوبوكس_كونتينيرس_هل_ريموفيد` | `yellowbox.containers.is_removed` | دالة |
| `يلوبوكس_كونتينيرس_وبلود_ملف` | `yellowbox.containers.upload_file` | دالة |
| `يلوبوكس_نيتوركس_انونيماوس_نيتورك` | `yellowbox.networks.anonymous_network` | دالة |
| `يلوبوكس_نيتوركس_تيمب_نيتورك` | `yellowbox.networks.temp_network` | دالة |
| `يلوبوكس_نيتوركس_ديسكونيكتينج` | `yellowbox.networks.disconnecting` | دالة |
| `يلوبوكس_نيتوركس_كونيكت` | `yellowbox.networks.connect` | دالة |
| `يلوبوكس_وتيلس_جلب_فري_بورت` | `yellowbox.utils.get_free_port` | دالة |
| `يلوبوكس_وتيلس_حدّث_دوكير_يكسبوس_هوست` | `yellowbox.utils.update_docker_expose_host` | دالة |
| `يلوبوكس_يكستراس_ازور_ستوراج_ازوريت_سيرفيك` | `yellowbox.extras.azure_storage.AzuriteService` | دالة |
| `يلوبوكس_يكستراس_ازور_ستوراج_ازوريت_سيرفيك_إيقاف` | `yellowbox.extras.azure_storage.AzuriteService.stop` | دالة |
| `يلوبوكس_يكستراس_ازور_ستوراج_ازوريت_سيرفيك_استارت` | `yellowbox.extras.azure_storage.AzuriteService.astart` | دالة |
| `يلوبوكس_يكستراس_ازور_ستوراج_ازوريت_سيرفيك_بدء` | `yellowbox.extras.azure_storage.AzuriteService.start` | دالة |
| `يلوبوكس_يكستراس_ازور_ستوراج_ازوريت_سيرفيك_كلينت_بورت` | `yellowbox.extras.azure_storage.AzuriteService.client_port` | دالة |
| `يلوبوكس_يكستراس_ازور_ستوراج_ازوريت_سيرفيك_كونيكت` | `yellowbox.extras.azure_storage.AzuriteService.connect` | دالة |
| `يلوبوكس_يكستراس_ريديس_ألحق_حالة` | `yellowbox.extras.redis.append_state` | دالة |
| `يلوبوكس_يكستراس_ريديس_ريديس_سيرفيك` | `yellowbox.extras.redis.RedisService` | دالة |
| `يلوبوكس_يكستراس_ريديس_ريديس_سيرفيك_استارت` | `yellowbox.extras.redis.RedisService.astart` | دالة |
| `يلوبوكس_يكستراس_ريديس_ريديس_سيرفيك_بدء` | `yellowbox.extras.redis.RedisService.start` | دالة |
| `يلوبوكس_يكستراس_ريديس_ريديس_سيرفيك_ريسيت_حالة` | `yellowbox.extras.redis.RedisService.reset_state` | دالة |
| `يلوبوكس_يكستراس_ريديس_ريديس_سيرفيك_ضبط_حالة` | `yellowbox.extras.redis.RedisService.set_state` | دالة |
| `يلوبوكس_يكستراس_ريديس_ريديس_سيرفيك_ضبط_ردب` | `yellowbox.extras.redis.RedisService.set_rdb` | دالة |
| `يلوبوكس_يكستراس_ريديس_ريديس_سيرفيك_كلينت` | `yellowbox.extras.redis.RedisService.client` | دالة |
| `يلوبوكس_يكستراس_ريديس_ريديس_سيرفيك_كلينت_بورت` | `yellowbox.extras.redis.RedisService.client_port` | دالة |
| `يلوبوكس_يكستراس_فاك_جكس_فاك_جوجل_كلاود_ستوراج` | `yellowbox.extras.fake_gcs.FakeGoogleCloudStorage` | دالة |
| `يلوبوكس_يكستراس_فاك_جكس_فاك_جوجل_كلاود_ستوراج_إنشاء_بوكيت` | `yellowbox.extras.fake_gcs.FakeGoogleCloudStorage.create_bucket` | دالة |
| `يلوبوكس_يكستراس_فاك_جكس_فاك_جوجل_كلاود_ستوراج_احذف_بوكيت` | `yellowbox.extras.fake_gcs.FakeGoogleCloudStorage.delete_bucket` | دالة |
| `يلوبوكس_يكستراس_فاك_جكس_فاك_جوجل_كلاود_ستوراج_استارت` | `yellowbox.extras.fake_gcs.FakeGoogleCloudStorage.astart` | دالة |
| `يلوبوكس_يكستراس_فاك_جكس_فاك_جوجل_كلاود_ستوراج_امسح_بوكيت` | `yellowbox.extras.fake_gcs.FakeGoogleCloudStorage.clear_bucket` | دالة |
| `يلوبوكس_يكستراس_فاك_جكس_فاك_جوجل_كلاود_ستوراج_باتش_جكلاود_يو` | `yellowbox.extras.fake_gcs.FakeGoogleCloudStorage.patch_gcloud_aio` | دالة |
| `يلوبوكس_يكستراس_فاك_جكس_فاك_جوجل_كلاود_ستوراج_بدء` | `yellowbox.extras.fake_gcs.FakeGoogleCloudStorage.start` | دالة |
| `يلوبوكس_يكستراس_فاك_جكس_فاك_جوجل_كلاود_ستوراج_كلينت_بورت` | `yellowbox.extras.fake_gcs.FakeGoogleCloudStorage.client_port` | دالة |
| `يلوبوكس_يكستراس_فاك_جكس_فاك_جوجل_كلاود_ستوراج_كونتينير_ورل` | `yellowbox.extras.fake_gcs.FakeGoogleCloudStorage.container_url` | دالة |
| `يلوبوكس_يكستراس_فاك_جكس_فاك_جوجل_كلاود_ستوراج_لوكال_ورل` | `yellowbox.extras.fake_gcs.FakeGoogleCloudStorage.local_url` | دالة |
| `يلوبوكس_يكستراس_فاك_جكس_فاك_جوجل_كلاود_ستوراج_هوست_ورل` | `yellowbox.extras.fake_gcs.FakeGoogleCloudStorage.host_url` | دالة |
| `يلوبوكس_يكستراس_لوجستاش_فاك_لوجستاش_سيرفيك` | `yellowbox.extras.logstash.FakeLogstashService` | دالة |
| `يلوبوكس_يكستراس_لوجستاش_فاك_لوجستاش_سيرفيك_إيقاف` | `yellowbox.extras.logstash.FakeLogstashService.stop` | دالة |
| `يلوبوكس_يكستراس_لوجستاش_فاك_لوجستاش_سيرفيك_اسيرت_لوجس` | `yellowbox.extras.logstash.FakeLogstashService.assert_logs` | دالة |
| `يلوبوكس_يكستراس_لوجستاش_فاك_لوجستاش_سيرفيك_اسيرت_نو_لوجس` | `yellowbox.extras.logstash.FakeLogstashService.assert_no_logs` | دالة |
| `يلوبوكس_يكستراس_لوجستاش_فاك_لوجستاش_سيرفيك_بدء` | `yellowbox.extras.logstash.FakeLogstashService.start` | دالة |
| `يلوبوكس_يكستراس_لوجستاش_فاك_لوجستاش_سيرفيك_صفّي_ريكوردس` | `yellowbox.extras.logstash.FakeLogstashService.filter_records` | دالة |
| `يلوبوكس_يكستراس_لوجستاش_فاك_لوجستاش_سيرفيك_هل_اليف` | `yellowbox.extras.logstash.FakeLogstashService.is_alive` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_ريكويست_كابتور_سكوب_يكسبيكتاتيون` | `yellowbox.extras.webserver.request_capture.ScopeExpectation` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_ريكويست_كابتور_سكوب_يكسبيكتاتيون_سكوب_ميسماتش_ريسونس` | `yellowbox.extras.webserver.request_capture.ScopeExpectation.scope_mismatch_reasons` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_كلاس_يندبوينت_HTTP_يندبوينت_تيمبلات` | `yellowbox.extras.webserver.class_endpoint.HTTPEndpointTemplate` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_كلاس_يندبوينت_HTTP_يندبوينت_تيمبلات_كونستروكتور` | `yellowbox.extras.webserver.class_endpoint.HTTPEndpointTemplate.constructor` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_كلاس_يندبوينت_WS_يندبوينت_تيمبلات` | `yellowbox.extras.webserver.class_endpoint.WSEndpointTemplate` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_كلاس_يندبوينت_WS_يندبوينت_تيمبلات_كونستروكتور` | `yellowbox.extras.webserver.class_endpoint.WSEndpointTemplate.constructor` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_كلاس_يندبوينت_كلاس_هتب_يندبوينت` | `yellowbox.extras.webserver.class_endpoint.class_http_endpoint` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_كلاس_يندبوينت_كلاس_وس_يندبوينت` | `yellowbox.extras.webserver.class_endpoint.class_ws_endpoint` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_كلاس_يندبوينت_يندبوينت_تيمبلات` | `yellowbox.extras.webserver.class_endpoint.EndpointTemplate` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_كلاس_يندبوينت_يندبوينت_تيمبلات_كونستروكت` | `yellowbox.extras.webserver.class_endpoint.EndpointTemplate.construct` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور` | `yellowbox.extras.webserver.http_request_capture.BodyValidator` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_جسون` | `yellowbox.extras.webserver.http_request_capture.BodyValidatorJson` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_جسون_ريبر_طبّق` | `yellowbox.extras.webserver.http_request_capture.BodyValidatorJson.repr_map` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_جسون_سوبماب` | `yellowbox.extras.webserver.http_request_capture.BodyValidatorJsonSubmap` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_جسون_سوبماب_ريبر_طبّق` | `yellowbox.extras.webserver.http_request_capture.BodyValidatorJsonSubmap.repr_map` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_جسون_سوبماب_فاليدات` | `yellowbox.extras.webserver.http_request_capture.BodyValidatorJsonSubmap.validate` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_جسون_فاليدات` | `yellowbox.extras.webserver.http_request_capture.BodyValidatorJson.validate` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_ريبر_طبّق` | `yellowbox.extras.webserver.http_request_capture.BodyValidator.repr_map` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_فاليدات` | `yellowbox.extras.webserver.http_request_capture.BodyValidator.validate` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_كوستوم` | `yellowbox.extras.webserver.http_request_capture.BodyValidatorCustom` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_كوستوم_2` | `yellowbox.extras.webserver.http_request_capture.BodyValidatorCustom2` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_كوستوم_2_ريبر_طبّق` | `yellowbox.extras.webserver.http_request_capture.BodyValidatorCustom2.repr_map` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_كوستوم_2_فاليدات` | `yellowbox.extras.webserver.http_request_capture.BodyValidatorCustom2.validate` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_كوستوم_ريبر_طبّق` | `yellowbox.extras.webserver.http_request_capture.BodyValidatorCustom.repr_map` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_كوستوم_فاليدات` | `yellowbox.extras.webserver.http_request_capture.BodyValidatorCustom.validate` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_كونتينت` | `yellowbox.extras.webserver.http_request_capture.BodyValidatorContent` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_كونتينت_ريبر_طبّق` | `yellowbox.extras.webserver.http_request_capture.BodyValidatorContent.repr_map` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_كونتينت_فاليدات` | `yellowbox.extras.webserver.http_request_capture.BodyValidatorContent.validate` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_نص` | `yellowbox.extras.webserver.http_request_capture.BodyValidatorText` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_نص_ريبر_طبّق` | `yellowbox.extras.webserver.http_request_capture.BodyValidatorText.repr_map` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_بودي_فاليداتور_نص_فاليدات` | `yellowbox.extras.webserver.http_request_capture.BodyValidatorText.validate` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_ريكورديد_HTTP_ريكويست` | `yellowbox.extras.webserver.http_request_capture.RecordedHTTPRequest` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_ريكورديد_HTTP_ريكويست_جسون` | `yellowbox.extras.webserver.http_request_capture.RecordedHTTPRequest.json` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_ريكورديد_HTTP_ريكويست_فروم_ريكويست` | `yellowbox.extras.webserver.http_request_capture.RecordedHTTPRequest.from_request` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_ريكورديد_HTTP_ريكويست_نص` | `yellowbox.extras.webserver.http_request_capture.RecordedHTTPRequest.text` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_ريكورديد_HTTP_ريكويستس` | `yellowbox.extras.webserver.http_request_capture.RecordedHTTPRequests` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_ريكورديد_HTTP_ريكويستس_اسيرت_أي_ريكويست` | `yellowbox.extras.webserver.http_request_capture.RecordedHTTPRequests.assert_any_request` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_ريكورديد_HTTP_ريكويستس_اسيرت_ريكويستيد` | `yellowbox.extras.webserver.http_request_capture.RecordedHTTPRequests.assert_requested` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_ريكورديد_HTTP_ريكويستس_اسيرت_ريكويستيد_ونك` | `yellowbox.extras.webserver.http_request_capture.RecordedHTTPRequests.assert_requested_once` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_ريكورديد_HTTP_ريكويستس_اسيرت_ريكويستيد_ونك_ويث` | `yellowbox.extras.webserver.http_request_capture.RecordedHTTPRequests.assert_requested_once_with` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_ريكورديد_HTTP_ريكويستس_اسيرت_ريكويستيد_ويث` | `yellowbox.extras.webserver.http_request_capture.RecordedHTTPRequests.assert_requested_with` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_ريكورديد_HTTP_ريكويستس_اسيرت_نوت_ريكويستيد` | `yellowbox.extras.webserver.http_request_capture.RecordedHTTPRequests.assert_not_requested` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_ريكورديد_HTTP_ريكويستس_اسيرت_يملك_ريكويستس` | `yellowbox.extras.webserver.http_request_capture.RecordedHTTPRequests.assert_has_requests` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_يكسبيكتيد_HTTP_ريكويست` | `yellowbox.extras.webserver.http_request_capture.ExpectedHTTPRequest` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_هتب_ريكويست_كابتور_يكسبيكتيد_HTTP_ريكويست_مطابقات` | `yellowbox.extras.webserver.http_request_capture.ExpectedHTTPRequest.matches` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_وتيل_تكرار_سيد_يفيكتس` | `yellowbox.extras.webserver.util.iter_side_effects` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_وتيل_ريسون_هل_ني` | `yellowbox.extras.webserver.util.reason_is_ne` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_وتيل_فيربوس_هتب_سيد_يفيكت` | `yellowbox.extras.webserver.util.verbose_http_side_effect` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_وتيل_لوير_مفاتيح` | `yellowbox.extras.webserver.util.lower_keys` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_وتيل_ميسماتش_ريسون` | `yellowbox.extras.webserver.util.MismatchReason` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_ريكورديد_WS_ترانسكريبت` | `yellowbox.extras.webserver.ws_request_capture.RecordedWSTranscript` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_ريكورديد_WS_ترانسكريبت_فروم_كونيكتيون` | `yellowbox.extras.webserver.ws_request_capture.RecordedWSTranscript.from_connection` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_ريكورديد_WS_ترانسكريبتس` | `yellowbox.extras.webserver.ws_request_capture.RecordedWSTranscripts` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_ريكورديد_WS_ترانسكريبتس_اسيرت_أي_ريكويست` | `yellowbox.extras.webserver.ws_request_capture.RecordedWSTranscripts.assert_any_request` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_ريكورديد_WS_ترانسكريبتس_اسيرت_ريكويستيد` | `yellowbox.extras.webserver.ws_request_capture.RecordedWSTranscripts.assert_requested` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_ريكورديد_WS_ترانسكريبتس_اسيرت_ريكويستيد_ونك` | `yellowbox.extras.webserver.ws_request_capture.RecordedWSTranscripts.assert_requested_once` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_ريكورديد_WS_ترانسكريبتس_اسيرت_ريكويستيد_ونك_ويث` | `yellowbox.extras.webserver.ws_request_capture.RecordedWSTranscripts.assert_requested_once_with` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_ريكورديد_WS_ترانسكريبتس_اسيرت_ريكويستيد_ويث` | `yellowbox.extras.webserver.ws_request_capture.RecordedWSTranscripts.assert_requested_with` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_ريكورديد_WS_ترانسكريبتس_اسيرت_نوت_ريكويستيد` | `yellowbox.extras.webserver.ws_request_capture.RecordedWSTranscripts.assert_not_requested` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_ريكورديد_WS_ميساج` | `yellowbox.extras.webserver.ws_request_capture.RecordedWSMessage` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_ريكوردير_يندبوينت` | `yellowbox.extras.webserver.ws_request_capture.RecorderEndpoint` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_سيندير` | `yellowbox.extras.webserver.ws_request_capture.Sender` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_ويب_سوكيت_ريكوردير` | `yellowbox.extras.webserver.ws_request_capture.WebSocketRecorder` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_ويب_سوكيت_ريكوردير_ريسيف` | `yellowbox.extras.webserver.ws_request_capture.WebSocketRecorder.receive` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_ويب_سوكيت_ريكوردير_سيند` | `yellowbox.extras.webserver.ws_request_capture.WebSocketRecorder.send` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_يكسبيكتيد_WS_ترانسكريبت` | `yellowbox.extras.webserver.ws_request_capture.ExpectedWSTranscript` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_يكسبيكتيد_WS_ترانسكريبت_مطابقات` | `yellowbox.extras.webserver.ws_request_capture.ExpectedWSTranscript.matches` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_يكسبيكتيد_WS_ميساج` | `yellowbox.extras.webserver.ws_request_capture.ExpectedWSMessage` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_وس_ريكويست_كابتور_يكسبيكتيد_WS_ميساج_مطابقات` | `yellowbox.extras.webserver.ws_request_capture.ExpectedWSMessage.matches` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_ويبسيرفير_هاندلير_خطأ` | `yellowbox.extras.webserver.webserver.HandlerError` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_ويبسيرفير_ويب_سيرفير` | `yellowbox.extras.webserver.webserver.WebServer` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_ويبسيرفير_ويب_سيرفير_أضف_هتب_يندبوينت` | `yellowbox.extras.webserver.webserver.WebServer.add_http_endpoint` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_ويبسيرفير_ويب_سيرفير_أضف_وس_يندبوينت` | `yellowbox.extras.webserver.webserver.WebServer.add_ws_endpoint` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_ويبسيرفير_ويب_سيرفير_إيقاف` | `yellowbox.extras.webserver.webserver.WebServer.stop` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_ويبسيرفير_ويب_سيرفير_احذف_هتب_يندبوينت` | `yellowbox.extras.webserver.webserver.WebServer.remove_http_endpoint` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_ويبسيرفير_ويب_سيرفير_احذف_وس_يندبوينت` | `yellowbox.extras.webserver.webserver.WebServer.remove_ws_endpoint` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_ويبسيرفير_ويب_سيرفير_باتش_هتب_يندبوينت` | `yellowbox.extras.webserver.webserver.WebServer.patch_http_endpoint` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_ويبسيرفير_ويب_سيرفير_باتش_وس_يندبوينت` | `yellowbox.extras.webserver.webserver.WebServer.patch_ws_endpoint` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_ويبسيرفير_ويب_سيرفير_بدء` | `yellowbox.extras.webserver.webserver.WebServer.start` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_ويبسيرفير_ويب_سيرفير_ريس_فروم_بيندينج` | `yellowbox.extras.webserver.webserver.WebServer.raise_from_pending` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_ويبسيرفير_ويب_سيرفير_كونتينير_ورل` | `yellowbox.extras.webserver.webserver.WebServer.container_url` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_ويبسيرفير_ويب_سيرفير_لوكال_ورل` | `yellowbox.extras.webserver.webserver.WebServer.local_url` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_ويبسيرفير_ويب_سيرفير_هل_اليف` | `yellowbox.extras.webserver.webserver.WebServer.is_alive` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_بيند_سيد_يفيكت` | `yellowbox.extras.webserver.endpoints.bind_side_effect` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_موك_HTTP_يندبوينت` | `yellowbox.extras.webserver.endpoints.MockHTTPEndpoint` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_موك_HTTP_يندبوينت_باتش` | `yellowbox.extras.webserver.endpoints.MockHTTPEndpoint.patch` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_موك_HTTP_يندبوينت_جلب` | `yellowbox.extras.webserver.endpoints.MockHTTPEndpoint.get` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_موك_HTTP_يندبوينت_راوت` | `yellowbox.extras.webserver.endpoints.MockHTTPEndpoint.route` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_موك_HTTP_يندبوينت_كابتور_كالس` | `yellowbox.extras.webserver.endpoints.MockHTTPEndpoint.capture_calls` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_موك_WS_يندبوينت` | `yellowbox.extras.webserver.endpoints.MockWSEndpoint` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_موك_WS_يندبوينت_باتش` | `yellowbox.extras.webserver.endpoints.MockWSEndpoint.patch` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_موك_WS_يندبوينت_جلب` | `yellowbox.extras.webserver.endpoints.MockWSEndpoint.get` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_موك_WS_يندبوينت_كابتور_كالس` | `yellowbox.extras.webserver.endpoints.MockWSEndpoint.capture_calls` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_هتب_يندبوينت` | `yellowbox.extras.webserver.endpoints.http_endpoint` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_وس_يندبوينت` | `yellowbox.extras.webserver.endpoints.ws_endpoint` | دالة |
| `يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_يندبوينت_باتش` | `yellowbox.extras.webserver.endpoints.EndpointPatch` | دالة |
| `يلوبوكس_يماج_بويلد_اسينك_بويلد_يماج` | `yellowbox.image_build.async_build_image` | دالة |
| `يلوبوكس_يماج_بويلد_بويلد_يماج` | `yellowbox.image_build.build_image` | دالة |
| `يلوبوكس_يماج_بويلد_دوكيرفيل_بارس_خطأ` | `yellowbox.image_build.DockerfileParseError` | دالة |
| `يلوبوكس_وتيلس_AF_INET` | `yellowbox.utils.AF_INET` | ثابت |
| `يلوبوكس_وتيلس_SOCK_تدفق` | `yellowbox.utils.SOCK_STREAM` | ثابت |
| `يلوبوكس_وتيلس_SOL_سوكيت` | `yellowbox.utils.SOL_SOCKET` | ثابت |
| `يلوبوكس_وتيلس_SO_ريوسيدر` | `yellowbox.utils.SO_REUSEADDR` | ثابت |
| `يلوبوكس_وتيلس_دوكير_يكسبوس_HOST` | `yellowbox.utils.DOCKER_EXPOSE_HOST` | ثابت |
| `يلوبوكس_يكستراس_ازور_ستوراج_BLOB_ستوراج_افتراضي_PORT` | `yellowbox.extras.azure_storage.BLOB_STORAGE_DEFAULT_PORT` | ثابت |
| `يلوبوكس_يكستراس_ازور_ستوراج_افتراضي_اكاونت_KEY` | `yellowbox.extras.azure_storage.DEFAULT_ACCOUNT_KEY` | ثابت |
| `يلوبوكس_يكستراس_ازور_ستوراج_افتراضي_اكاونت_NAME` | `yellowbox.extras.azure_storage.DEFAULT_ACCOUNT_NAME` | ثابت |
| `يلوبوكس_يكستراس_ازور_ستوراج_دوكير_يكسبوس_HOST` | `yellowbox.extras.azure_storage.DOCKER_EXPOSE_HOST` | ثابت |
| `يلوبوكس_يكستراس_ريديس_REDIS_افتراضي_PORT` | `yellowbox.extras.redis.REDIS_DEFAULT_PORT` | ثابت |
| `يلوبوكس_يكستراس_ريديس_افتراضي_RDB_PATH` | `yellowbox.extras.redis.DEFAULT_RDB_PATH` | ثابت |
| `يلوبوكس_يكستراس_ريديس_دوكير_يكسبوس_HOST` | `yellowbox.extras.redis.DOCKER_EXPOSE_HOST` | ثابت |
| `يلوبوكس_يكستراس_فاك_جكس_FAKE_GCS_افتراضي_PORT` | `yellowbox.extras.fake_gcs.FAKE_GCS_DEFAULT_PORT` | ثابت |
| `يلوبوكس_يكستراس_فاك_جكس_دوكير_يكسبوس_HOST` | `yellowbox.extras.fake_gcs.DOCKER_EXPOSE_HOST` | ثابت |
| `يلوبوكس_يكستراس_ويبسيرفير_كلاس_يندبوينت_TYPE_تشيكينج` | `yellowbox.extras.webserver.class_endpoint.TYPE_CHECKING` | ثابت |
| `يلوبوكس_يكستراس_ويبسيرفير_وتيل_TYPE_تشيكينج` | `yellowbox.extras.webserver.util.TYPE_CHECKING` | ثابت |
| `يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_HTTP_500_ينتيرنال_سيرفير_ERROR` | `yellowbox.extras.webserver.endpoints.HTTP_500_INTERNAL_SERVER_ERROR` | ثابت |
| `يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_TYPE_تشيكينج` | `yellowbox.extras.webserver.endpoints.TYPE_CHECKING` | ثابت |
| `يلوبوكس_يكستراس_ويبسيرفير_يندبوينتس_WS_1011_ينتيرنال_ERROR` | `yellowbox.extras.webserver.endpoints.WS_1011_INTERNAL_ERROR` | ثابت |
