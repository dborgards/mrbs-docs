# 文本和翻译

MRBS 将应用程序词汇、站点专用文本、帮助页面和本 MkDocs 手册分开管理。请在合适的层级进行修改，以免增加升级难度。

| 任务 | 正确的位置 |
| --- | --- |
| 重命名一次安装的标签 | `$vocab_override` 在 `config.inc.php` |
| 添加或改进MRBS UI语言 | `web/lang/lang.<language>` |
| 翻译或自定义应用程序内帮助页面 | `web/site_faq/site_faq_<language>.html` |
| 翻译本手册 | `docs/`以下的语言后缀文件 |

## 覆盖一个网站的措辞

请勿仅仅为了重命名“Room”或更改网站标题而编辑已提供的语言文件。在`web/lang/lang.en`中找到令牌，然后覆盖它：

```php
$vocab_override['en']['mrbs'] = 'Resource Booking';
$vocab_override['de']['mrbs'] = 'Ressourcenbuchung';
$vocab_override['fr']['mrbs'] = 'Réservation de ressources';
$vocab_override['es']['mrbs'] = 'Reserva de recursos';
```

索引顺序始终是语言，然后是标记：`$vocab_override[LANG][TOKEN]`。

有用的站点定义令牌包括：

```php
$vocab_override['en']['room.coffee_machine'] = 'Coffee machine';
$vocab_override['en']['entry.catering'] = 'Catering';
$vocab_override['en']['entry.description.placeholder'] =
    'Add information for the room team';
$vocab_override['en']['users.zip_code.oninvalid'] =
    'Enter a valid ZIP code';
$vocab_override['en']['type.C'] = 'Customer booking';
```

自定义字段标记在[自定义字段](custom-fields.md)中进行了描述。预订类型描述使用`type.X`，其中`X`是配置的类型代码。

覆盖在升级后仍然存在，因为它们存在于站点配置中。如果版本更改了原始标记或其上下文，请重新检查它们的含义。

## 保留替换标记

语言字符串可以包含 `printf` 标记，例如 `%s`、`%d`，或位置形式，例如 `%1$d`。保留每个标记及其类型。翻译只能使用位置形式对参数进行重新排序。

还保留特意的 HTML 片段、标点符号语义和周围的空格。如果适用，测试字符串的计数为零、一和多。

请使用 MessageFormatter 处理复数，并在每个模式中包含 `other`。没有 `intl` 时，仅支持用于 1 的 `one` 和其余情况的 `other`。

预订限制、报名人数和密码重置消息现在使用 MessageFormatter。`$vocab_override` 中旧的 `sprintf` 格式仍可使用，但传入具名参数时会出现弃用警告。

```php
$vocab_override['en']['duration_hours'] =
    '{0, plural, one {# hour} other {# hours}}';
$vocab_override['en']['type_not_allowed'] =
    'You cannot book {room} for events of type {type}.';
```

### MessageFormatter · iCalendar {#calendar-messages}

导入日历时，有关新区域、新房间和事件数量的消息现在使用 MessageFormatter。即使没有 `intl`，也可使用 ICU 的单引号语法。

```php
$vocab_override['en']['creating_new_area'] = "Adding area ''{area}''";
$vocab_override['en']['creating_new_room'] = "Adding room ''{room}''";
$vocab_override['en']['events_imported'] =
    '{n, plural, one {# event imported} other {# events imported}}';
$vocab_override['en']['events_not_imported'] =
    '{n, plural, one {# event not imported} other {# events not imported}}';
```

[`LANGUAGE.md`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/LANGUAGE.md) · [`message_formatter_categories.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/message_formatter_categories.php)

## 选择界面语言

默认情况下，MRBS从浏览器中选择语言：

```php
$disable_automatic_language_changing = false;
```

强制使用一种语言：

```php
$disable_automatic_language_changing = true;
$default_language_tokens = 'de';
```

该令牌必须与可用的 `web/lang/lang.*` 文件匹配。日期和时间的区域设置选择可以单独覆盖：

```php
$override_locale = 'de-DE';
$cli_language = 'de';
```

`$override_locale` 还必须得到服务器操作系统的支持。 `$cli_language` 控制在浏览器外部运行的命令。为了进行诊断，`$language_debug = true`将语言和区域设置信息写入错误日志；排除故障后再次禁用它。

## 添加或维护应用程序语言

英文文件是参考和后备。要创建检测到的标记为 `xx` 的语言：

```console
cp web/lang/lang.en web/lang/lang.xx
```

然后：

1. 保留PHP开头行和每个`$vocab`键。
2. 翻译字符串值，而不是标记名称。
3. 将文件另存为 UTF-8。
4. 不要使用除 `&nbsp;` 之外的 HTML 实体；直接写入UTF-8字符。
5. 保留替换标记和有意标记。
6. 验证 PHP 语法。

```console
php -l web/lang/lang.xx
```

MRBS · `$vocab_override` → `lang.xx` → `$default_language_tokens` → `lang.en`

### 检查完整性

请从网站目录中删除所有旧版 `checklang.php` 文件。

请在测试副本上运行 `check_language.php`。只有列在 `$auth['check_language_users']` 中的管理员才能使用此工具。

```php
$auth['check_language_users'] = ['alice', 'bob'];
```

Docker · `MRBS_CHECK_LANGUAGE_USERS=alice,bob`

[`web/check_language.php`](https://github.com/meeting-room-booking-system/mrbs-code/blob/v1.14.2/web/check_language.php) · `https://example.org/mrbs/check_language.php`

请选择语言并先模拟更新文件，检查是否存在重复的键，再保存更改。实际更新时，原文件会备份为 `lang.xx.old`。

## 翻译应用程序内帮助页面

帮助文本并非来自 `$vocab`。它是单独存储的：

```text
web/site_faq/site_faq.html
web/site_faq/site_faq_de.html
web/site_faq/site_faq_fr.html
web/site_faq/site_faq_es.html
```

选择不带下划线的后缀：

```php
$faqfilelang = 'de';
```

为了兼容性，接受诸如 `'_de'` 之类的旧值，但已弃用。该设置独立于浏览器语言，因此请测试所选的常见问题解答是否与目标受众相匹配。升级期间必须记录并重新应用或合并对已发送的常见问题解答文件的本地编辑。

## 翻译本手册

文档网站使用后缀文件：

```text
docs/admin-guide/custom-fields.md
docs/admin-guide/custom-fields.de.md
docs/admin-guide/custom-fields.fr.md
docs/admin-guide/custom-fields.es.md
```

英语是备用文档。这些文件不会影响 MRBS 应用程序 UI 或其帮助页面。

## 升级安全的工作流程

1. 将仅限站点的措辞放入`$vocab_override`。
2. 保留本地维护的语言和常见问题解答文件的列表。
3. 将新的 `lang.en` 与之前的版本进行比较，以了解添加或更改的令牌。
4. 在每个更改的语言文件上运行 `php -l`。
5. 在受限开发实例上运行 `check_language.php`。
6. 单独查看常见问题解答更改。
7. 在部署之前测试所有活动语言。

## 验证清单

- 浏览器检测并强制默认选择期望的语言。
- 缺失的标记会回退为可理解的英语。
- 导航、表单、错误、批准和管理页面正确呈现。
- `%s`、`%d` 和位置标记接收正确的值。
- 日期、时间、工作日和时区使用预期的区域设置。
- 电子邮件主题和正文、报告、导出和命令行作业使用预期语言。
- 自定义字段、预订类型、占位符和验证消息均已翻译。
- 帮助页面使用预期的 `site_faq` 文件。
- 日志不包含持久语言调试或敏感表单值。
