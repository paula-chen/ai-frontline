import inspect, graphics
print(repr(graphics.tokens("hello world", "en")))
print(repr(graphics.tokens("你好 AI 世界", "zh")))
print(repr(graphics.wrap_px("one\ntwo",40,1000,"en")))
