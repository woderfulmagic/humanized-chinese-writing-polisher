# style_samples 使用说明

把用户自己的真实表达样本放在这个文件夹里，用来让 Skill 提炼个人写作和说话风格。

## 推荐放入的材料

优先级从高到低：

1. 自己不念稿时的视频 SRT 字幕。
2. 直播、播客、课程的逐字稿。
3. 自己写过并且满意的文章。
4. 微信语音转文字、演讲稿、朋友圈长文。
5. 明确想学习的对标账号公开字幕稿。

## 推荐数量

- 最少：1-2 篇，可以做轻量参考。
- 推荐：5-20 篇，可以形成稳定风格。
- 很多：20 篇以上，可以按内容类型分类。

## 命名建议

```text
YYYYMMDD-topic-source.srt
YYYYMMDD-topic-article.md
YYYYMMDD-topic-transcript.txt
```

示例：

```text
2026-06-10-ai-writing-video.srt
2026-06-10-business-analysis-article.md
```

## 分类建议

如果样本很多，可以建立子文件夹：

```text
style_samples/
├── video_scripts/
├── articles/
├── livestreams/
└── benchmark_accounts/
```

## 隐私提醒

不要放入不希望模型处理的隐私内容，例如：

- 身份证号、手机号、住址
- 未公开合同或商业机密
- 私密聊天记录
- 未授权的他人隐私材料

如样本中包含隐私，先手动脱敏。

## SRT 清洗

可以使用脚本清洗 SRT：

```bash
python scripts/clean_srt.py style_samples --out cleaned_style_samples
```

清洗后会去掉序号、时间轴和常见标签，保留纯文本。

## 使用方式

当你要让 Skill 模仿个人风格时，可以告诉 ChatGPT：

```text
请先参考 style_samples 里的样本，提炼我的说话风格，然后按这个风格润色下面的稿子。
```

如果只想让它参考某几份样本，可以指定文件名。
