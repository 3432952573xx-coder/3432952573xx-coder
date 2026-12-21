import json
import sys

activity = json.load(sys.stdin)["data"]["user"]["contributionsCollection"]
calendar = activity["contributionCalendar"]
days = sum(day["contributionCount"] > 0 for week in calendar["weeks"]
           for day in week["contributionDays"])
metrics = [
    ("贡献次数", calendar["totalContributions"]),
    ("活跃天数", days),
    ("代码提交", activity["totalCommitContributions"]),
    ("合并请求", activity["totalPullRequestContributions"]),
]

print("""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 174" width="960" height="174">
<title>GitHub 过去一年的贡献</title>
<linearGradient id="night">
  <stop stop-color="#071b40"/>
  <stop offset=".52" stop-color="#132962"/>
  <stop offset="1" stop-color="#33205f"/>
</linearGradient>
<rect width="960" height="174" rx="12" fill="url(#night)"/>
<path d="M240 38v98M480 38v98M720 38v98" stroke="#49639b"/>
<path id="spark" fill="#a49eff" d="M-3-9h6v6h6v6H3v6h-6V3h-6v-6h6z" transform="translate(240 87)"/>
<use href="#spark" x="240"/><use href="#spark" x="480"/>
<g text-anchor="middle" font-family="system-ui,sans-serif">""")
for i, (label, value) in enumerate(metrics):
    color = ("#94d5ff", "#adc6ff", "#c1b5ff", "#dfbdff")[i]
    print(f"""<g transform="translate({120 + i * 240} 0)">
    <text y="89" font-size="56" font-weight="bold" fill="{color}">{value}</text>
    <text y="132" font-size="25" fill="#f3eaff">{label}</text></g>""")
print("</g></svg>")
