class ParserAgent:
    def parse(self, content, mime_type):
        try:
            return content.decode("utf-8", errors="ignore")
        except:
            return ""