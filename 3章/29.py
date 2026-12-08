import json
import urllib.parse
import urllib.request


def get_flag_image_url(info):
  flag_name = info.get("国旗画像", "").strip()
  if not flag_name:
    return None

  # 念のため "ファイル:" プレフィックスを揃える
  if not flag_name.startswith(("ファイル:", "File:")):
    title = "ファイル:" + flag_name
  else:
    title = flag_name

  params = {
      "action": "query",
      "format": "json",
      "prop": "imageinfo",
      "titles": title,
      "iiprop": "url",
  }
  url = "https://ja.wikipedia.org/w/api.php?" + urllib.parse.urlencode(params)

  req = urllib.request.Request(
      url, headers={"User-Agent": "NLP100KnockStudy/1.0"}
  )
  with urllib.request.urlopen(req) as resp:
    data = json.loads(resp.read().decode("utf-8"))

  pages = data.get("query", {}).get("pages", {})
  for page in pages.values():
    imageinfo = page.get("imageinfo")
    if imageinfo:
      return imageinfo[0].get("url")

  return None


flag_url = get_flag_image_url(uk_info)
print("国旗画像のURL:", flag_url)
