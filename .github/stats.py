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
<rect width="960" height="174" rx="18" fill="#123c46"/>
<path d="M240 38v98M480 38v98M720 38v98" stroke="#38636b"/>
<g text-anchor="middle" font-family="system-ui,sans-serif">""")
for i, (label, value) in enumerate(metrics):
    color = "#ffb687" if i == 0 else "#a4eee0"
    print(f"""<g transform="translate({120 + i * 240} 0)">
    <text y="89" font-size="56" font-weight="bold" fill="{color}">{value}</text>
    <text y="132" font-size="22" fill="#e1f2f1">{label}</text></g>""")
print("</g></svg>")
