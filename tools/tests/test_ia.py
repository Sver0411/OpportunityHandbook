#!/usr/bin/env python3
"""IA 重构与写作模型的测试。

覆盖：
  * 一级栏目就是新的 12 个（顺序正确）
  * 旧 hash 深链通过重定向表仍然可达
  * 条目没有丢失（id 集合与基线一致），也没有重复标题
  * 摘要不再依赖「一句话」栏
  * 自然化：旗舰文章已改成文章结构，且都带「来源与更新」
  * 专题页引用主指南而不是复制正文
"""

from __future__ import annotations

import collections
import json
import pathlib
import re
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import meta as M  # noqa: E402

FACET_TOPICS = M.FACETS["topics"]["values"]

INDEX: dict = {}

def _expected_sections() -> list[str]:
    """左栏一级栏目：由 navigation.json 决定（可用 nav_label 覆盖显示名）。"""
    import json
    nav = json.loads((ROOT / "meta" / "navigation.json").read_text(encoding="utf-8"))
    return [(n.get("nav_label") or n["title"]) for n in nav["items"]]

NATURALIZED = [
    "grad-school-worth-it", "baoyan-vs-kaoyan", "overseas-is-it-for-me",
    "internship-worth-it", "offer-comparison", "job-hunting-resume",
    "first-job-what-to-trade-for",     "career-change-keep-capital", "research-undergrad-start",
    "competition-what-worth-joining", "certificate-what-is-worth-it",
]

# 基线：IA 重构前的条目总数（重构只搬运，不应丢内容）
# 条目 + 首页问题 + 待写的总数基线（防止内容丢失）。
# 2026-10-12：首页问题新增 5 条（实习时机 / 无回音诊断 / 转专业 / 联系导师 / 预算有限留学）。
# 2026-10-21：首页问题新增 2 条（读研排期 / 读博关卡），对应新增的硕士、博士阶段时间线。
# 2026-10-21（同日第二批）：首页问题新增 4 条（在职补学历 / 海外在读 / 研究生入学 / 第一代大学生），
# 并在 04 章新增条目 overseas-during-study（留学在读期间怎么用）。
# 2026-11-28：04 章新增条目 research-venue-tiers（期刊分区与影响因子怎么看），
# 配套专题页 docs/research/期刊与会议分级。
# 2026-11-28（同日第二批）：新增条目 research-publication-credit（论文算不算发表，
# 署名怎么算）与专题页 docs/research/版面费与开放获取。
BASELINE_ENTRIES = 492
BASELINE_COMPLETE = 434


def setUpModule() -> None:
    global INDEX
    INDEX, errors, warnings = M.build_index(ROOT)
    assert not errors, errors


def walk(nodes):
    for n in nodes:
        yield n
        yield from walk(n.get("children", []))


class Architecture(unittest.TestCase):
    def test_sections_and_order(self):
        labels = [s["label"] for s in INDEX["nav"]]
        self.assertEqual(labels, _expected_sections(), f"实际：{labels}")

    def test_depth_still_three(self):
        def depth(n):
            kids = n.get("children") or []
            return 1 + (max(depth(c) for c in kids) if kids else 0)
        self.assertLessEqual(max(depth(n) for n in INDEX["nav"]), 3)

    def test_book_files_follow_numbering(self):
        for p in sorted((ROOT / "book").glob("*.md")):
            if p.name == "README.md":
                continue
            self.assertRegex(p.name, r"^\d\d-", f"{p.name} 应以两位编号开头")
            front, _ = M.split_front_matter(p.read_text(encoding="utf-8"))
            num = p.name[:2]
            self.assertTrue(str(front.get("section", "")).startswith(num),
                            f"{p.name} 的 section 与文件名编号不一致：{front.get('section')}")

    def test_docs_have_section_and_subsection(self):
        for p in sorted((ROOT / "docs").rglob("*.md")):
            if p.name in ("README.md", "ROADMAP.md"):
                continue
            front, _ = M.split_front_matter(p.read_text(encoding="utf-8"))
            self.assertIn(str(front.get("section")),
                          ("13 专题手册", "14 路径时间线", "15 工具与模板",
                           "16 完整案例", "17 操作手册"),
                          f"{p} 未归入 10–14")
            self.assertTrue(front.get("subsection"), f"{p} 缺少 subsection")


class Redirects(unittest.TestCase):
    """旧 hash 深链必须仍然可达。"""

    def setUp(self):
        self.red = INDEX["redirects"]
        self.docs = {d["location"] for d in INDEX["all_docs"]}

    def test_old_docs_resolve(self):
        self.assertTrue(self.red["docs"], "重定向表不应为空")
        for old, new in self.red["docs"].items():
            self.assertIn(new, self.docs, f"{old} 重定向到不存在的 {new}")
            self.assertNotIn(old, self.docs, f"{old} 仍然存在，不需要重定向")

    def test_old_entries_resolve(self):
        routes = {e["route"] for e in INDEX["entries"]}
        routes |= {q["route"] for q in INDEX["questions"]}
        routes |= {x["route"] for x in INDEX["todos"]}   # 待写条目也在页面里渲染 与锚点
        for old, new in self.red["entries"].items():
            self.assertIn(new, routes, f"{old} 重定向到不存在的 {new}")

    def test_every_entry_has_route(self):
        self.assertTrue(all(e.get("route", "").startswith("#/doc/") for e in INDEX["entries"]))


class NoContentLoss(unittest.TestCase):
    def test_docs_are_navigable(self):
        """docs/ 下 status: complete 的文档必须挂到 Canonical IA。

        历史事故（2026-10-15）：连续两批内容补了 26 个时间线 / 表格 / playbook /
        专题页，只更新了章索引（book/10-11-13.md）与 README，**没有同步 IA**——
        而导航由 IA 生成。结果这些文档在正文里能被交叉链接读到，读者却在左栏
        找不到自己花时间写的文档。check_ia 的 Rule C 只管条目，不管文档，
        所以门禁当时是空的。

        例外：README / ROADMAP 与 meta/ 下的仓库内部规范文档不进用户导航。
        """
        import json as _json
        nav = _json.loads((ROOT / "meta" / "navigation.json").read_text(encoding="utf-8"))
        mounted: set[str] = set()

        def walk(ns):
            for n in ns:
                tg = n.get("target") or {}
                if tg.get("type") == "doc":
                    mounted.add(tg.get("location") or "")
                walk(n.get("children") or [])

        walk(nav["items"])
        missing = []
        for p in sorted((ROOT / "docs").rglob("*.md")):
            if p.name in ("README.md", "ROADMAP.md"):
                continue
            if "status: planned" in p.read_text(encoding="utf-8"):
                continue
            rel = str(p.relative_to(ROOT))[:-3]
            if rel not in mounted:
                missing.append(rel)
        self.assertEqual(missing, [],
                         f"这些文档没有挂到 Canonical IA（左栏里看不到）：{missing[:8]}")

    def test_counts_match_baseline(self):
        self.assertEqual(len(INDEX["entries"]) + len(INDEX["questions"]) + len(INDEX["todos"]),
                         BASELINE_ENTRIES)
        self.assertEqual(len(INDEX["entries"]), BASELINE_COMPLETE)

    def test_ids_unique(self):
        ids = [e["id"] for e in INDEX["entries"]] + [t["id"] for t in INDEX["todos"]]
        dup = {i for i in ids if ids.count(i) > 1}
        self.assertEqual(dup, set(), f"重复 id：{sorted(dup)}")

    def test_no_duplicate_titles(self):
        """同名标题只在 Canonical IA 的不同位置出现时才允许（如两个「推荐信」）。"""
        nav = json.loads(pathlib.Path("meta/navigation.json").read_text(encoding="utf-8"))
        mounted = set()
        def walk(ns):
            for n in ns:
                tg = n.get("target") or {}
                if tg.get("type") == "entry" and not n.get("children"):
                    mounted.add(tg["entry_id"])
                walk(n.get("children") or [])
        walk(nav["items"])
        by_title = {}
        for e in INDEX["entries"]:
            by_title.setdefault(e["title"], set()).add(e["id"])
        bad = []
        for title, ids in by_title.items():
            if len(ids) > 1:
                # 每一个同名条目都必须各自挂在 Canonical IA 的不同节点上
                if len(ids & mounted) != len(ids):
                    bad.append(title)
        self.assertEqual(sorted(bad), [], f"未在 Canonical IA 归位的重复标题：{sorted(bad)}")

    def test_canonical_topics_are_visible(self):
        """Canonical IA 明确列出的专题页必须出现在左栏（不再因 planned 被隐藏）。"""
        labels = {n["label"] for n in walk(INDEX["nav"])}
        for title in ("日本", "科研手册", "Offer 对比表", "AI 与数据", "信息差、机会焦虑与从众"):
            self.assertIn(title, labels, f"Canonical IA 里的《{title}》没有出现在左栏")


class WritingModel(unittest.TestCase):
    """摘要不再依赖「一句话」栏；正文可以是正常文章。"""

    def test_summary_from_metadata_first(self):
        meta_block = {"summary": "元数据里的摘要。"}
        self.assertEqual(M.entry_summary(meta_block, "- 一句话：\n  正文里的句子。"), "元数据里的摘要。")

    def test_summary_falls_back_to_first_paragraph(self):
        body = "### 小标题\n\n这是正文的第一段话，它足够长，可以当作摘要使用。\n\n## 第二节\n\n后面还有内容。"
        self.assertIn("这是正文的第一段话", M.entry_summary({}, body))

    def test_summary_skips_lists_and_headings(self):
        body = "- 一句话：\n  这是列表里的内容。\n\n## 标题\n\n真正的第一段在这里，长度也足够用来做摘要了。"
        got = M.entry_summary({}, body)
        self.assertNotIn("列表里的内容", got)
        self.assertIn("真正的第一段", got)

    def test_all_complete_entries_have_summary(self):
        for e in INDEX["entries"]:
            self.assertTrue(e.get("summary", "").strip(), f"{e['id']} 没有摘要")

    def test_naturalized_articles(self):
        text = "\n".join(p.read_text(encoding="utf-8") for p in (ROOT / "book").rglob("*.md"))
        for eid in NATURALIZED:
            block = re.search(r"### .*?\n\n```meta\n(?:(?!```).)*?id: " + re.escape(eid) +
                              r"[\s\S]*?(?=\n### |\Z)", text)
            self.assertIsNotNone(block, f"找不到 {eid}")
            body = block.group(0)
            # 旧模板的遗留正文可以并进来；正文自身不再用固定栏目
            own = body.split("\n## ", 1)[0]
            self.assertNotIn("- 一句话：", own, f"{eid} 的开篇仍在用旧模板")
            self.assertIn("## 来源与更新", body, f"{eid} 缺少来源与更新")
            self.assertIn("最后核实", body, f"{eid} 缺少核实日期")
            self.assertGreaterEqual(len(re.findall(r"^## ", body, re.M)), 3,
                                    f"{eid} 的小节太少，不算文章结构")

    def test_legacy_entries_still_renderable(self):
        # 未迁移的条目仍是旧格式，但必须带 metadata、能进搜索
        legacy = [e for e in INDEX["entries"] if e["id"] not in NATURALIZED]
        self.assertTrue(legacy)
        for e in legacy:
            self.assertTrue(e.get("evidence"))
            self.assertTrue(e.get("last_verified"))


class TopicManual(unittest.TestCase):
    """专题页引用主指南，不复制正文。"""

    def test_docs_are_self_contained_with_sources(self):
        """专题页与 Deep Dive 应自洽：至少有一个内部链接，并有「来源与更新」小节。

        手册不再只是链接目录，因此不再要求出现「本页是……」这类索引声明，
        但必须保留来源小节（事实有出处）与交叉引用（便于继续深入）。
        """
        # 只检查已经写好的文档：status: planned 的是仓库内的施工清单，
        # 正文尚未撰写，自然没有来源小节，也不进导航与搜索。
        files = [p for p in (ROOT / "docs").rglob("*.md")
                 if p.name not in ("README.md", "ROADMAP.md")
                 and "status: planned" not in p.read_text(encoding="utf-8")]
        self.assertTrue(files)
        for p in files:
            text = p.read_text(encoding="utf-8")
            self.assertIn("## 来源与更新", text, f"{p} 缺少来源与更新小节")
            self.assertIn("](", text, f"{p} 没有任何链接（页面应可继续深入）")

    def test_chapter_indexes_cover_their_docs(self):
        """索引章必须列全它负责的专题目录。

        09–13 章是 docs/ 的入口；漏掉一个文件，读者就少一条可发现的路。
        """
        INDEX = {
            "book/13-专题手册.md": ["countries", "country-playbooks", "careers", "career-guides",
                                    "research", "research-deep", "competitions", "competition-playbooks",
                                    "open-source", "projects", "learning", "certifications", "networking",
                                    "job-search", "career-growth", "entrepreneurship", "admissions",
                                    "manuals", "sources", "rights", "learning"],
            "book/14-路径时间线.md": ["timelines"],
            "book/15-工具与模板.md": ["tools"],
            "book/16-完整案例.md": ["cases"],
            "book/17-操作手册.md": ["playbooks"],
        }
        missing = []
        for idx, dirs in INDEX.items():
            text = (ROOT / idx).read_text(encoding="utf-8")
            for d in dirs:
                for f in sorted((ROOT / "docs" / d).glob("*.md")):
                    if f.stem not in text:
                        missing.append(f"{idx} ← docs/{d}/{f.name}")
        self.assertEqual(missing, [], f"索引章未列出这些专题文件：{missing[:6]}")

    def test_nav_group_target_matches_entry_files(self):
        """导航分组必须与文件结构一一对应。

        约定：一个 `## 分组` = 一个分册文件 = 一个导航分组。
        否则会出现「点某个分组却打开另一册」或「同一页被两个分组指向」，
        读者看到的就是分组名与页面标题对不上（历史上出现过一次：职业中段与年龄
        的两个条目当时放在 05-转行.md 里）。
        """
        nav = json.loads(pathlib.Path("meta/navigation.json").read_text(encoding="utf-8"))
        by_id = {e["id"]: e["location"] for e in INDEX["entries"]}
        problems = []

        def walk(nodes, parent_group=None, group_doc=None):
            for n in nodes:
                tg = n.get("target") or {}
                doc = group_doc
                if tg.get("type") == "doc":
                    doc = tg.get("location") or ""
                kids = n.get("children") or []
                if tg.get("type") == "entry":
                    loc = by_id.get(tg.get("entry_id") or "", "")
                    if group_doc and loc and loc != group_doc:
                        problems.append(f"{parent_group} > {n['title']}：条目在 {loc}，分组指向 {group_doc}")
                walk(kids, n["title"], doc)

        walk(nav["items"])
        self.assertEqual(problems, [], f"分组与所在文件不一致：{problems[:6]}")

    def test_h3_inside_entry_is_not_a_heading(self):
        """条目内部不能用 `###`（解析器把它当条目边界）。

        历史事故：加厚条目时用 `### 第一步 …` 写小节，导致该条目被切断——
        正文被拆成多段，`test_entries_have_related_links` 直接报「缺相关链接」。
        条目内部小节一律用 `##`；只有条目开头才允许 `###`，且必须紧跟 meta 块。
        """
        bad = []
        for p in sorted((ROOT / "book").rglob("*.md")):
            lines = p.read_text(encoding="utf-8").splitlines()
            for i, l in enumerate(lines):
                if not l.startswith("### "):
                    continue
                j = i + 1
                while j < len(lines) and not lines[j].strip():
                    j += 1
                nxt = lines[j] if j < len(lines) else ""
                if not nxt.startswith("```meta"):
                    bad.append(f"{p.relative_to(ROOT)}:{i+1} {l[4:][:20]}")
        self.assertEqual(bad, [], f"条目内部误用了 ### 作为小节（应改 ##）：{bad[:6]}")

    def test_no_entry_swallowed_by_code_fence(self):
        """不能有代码围栏把条目吞进去。

        历史事故：追加条目时多写了一行 ```，导致后面的条目被当成代码块内容，
        在索引里直接消失（表现为「条目数少了一条」）。这里逐行扫描代码块，
        一旦块内出现 `### ` 就判定失败。
        """
        problems = []
        for p in sorted((ROOT / "book").rglob("*.md")):
            lines = p.read_text(encoding="utf-8").splitlines()
            i = 0
            while i < len(lines):
                s = lines[i].strip()
                if s.startswith("```meta"):
                    i += 1
                    while i < len(lines) and lines[i].strip() != "```":
                        i += 1
                    i += 1
                    continue
                if s.startswith("```"):
                    i += 1
                    body = []
                    while i < len(lines) and not lines[i].strip().startswith("```"):
                        body.append(lines[i])
                        i += 1
                    i += 1
                    if any(b.startswith("### ") for b in body):
                        problems.append(str(p.relative_to(ROOT)))
                    continue
                i += 1
        self.assertEqual(sorted(set(problems)), [], f"这些文件里有条目被代码块吞掉：{sorted(set(problems))[:5]}")

    def test_every_direction_has_entries(self):
        """每个方向都要有足够条目：新增 topics 维度后，不能留下空壳方向。

        运营侧约定：任一方向至少 3 条，否则筛选器点进去是空的体验很差。
        """
        counts = collections.Counter()
        for e in INDEX["entries"]:
            for t in e.get("topics") or []:
                counts[t] += 1
        thin = {k: counts.get(k, 0) for k, _ in FACET_TOPICS if counts.get(k, 0) < 3}
        self.assertEqual(thin, {}, f"这些方向的条目少于 3 条：{thin}")

    def test_entries_have_related_links(self):
        """每个条目都要有「相关」小节且至少一条链接：读完一篇要能继续走。

        读者最常见的抱怨是「读完不知道下一步看什么」；这条门禁把它挡住。
        """
        import re as _re
        pat = _re.compile(r"### [^\n]+\n\n```meta\n[\s\S]*?\n```\n([\s\S]*?)(?=\n### |\Z)")
        missing = []
        for p in sorted((ROOT / "book").rglob("*.md")):
            for m in pat.finditer(p.read_text(encoding="utf-8")):
                body = m.group(1)
                rel = _re.search(r"## 相关\s*\n([\s\S]*?)(?=\n## |\Z)", body)
                if not rel or not _re.search(r"\]\([^)]+\)", rel.group(1)):
                    missing.append(str(p.relative_to(ROOT)))
        self.assertEqual(sorted(set(missing)), [], f"这些文件里有条目缺少「相关」链接：{sorted(set(missing))[:6]}")

    def test_docs_link_back_to_main_text(self):
        """专题页必须能回到主线：读者从模板/指南页要能走到对应的判断文章。

        docs/ 只写「怎么做」，判断在 book/；没有回链的页面等于断头路。
        README/ROADMAP 是索引页，不在此列。
        """
        files = [p for p in (ROOT / "docs").rglob("*.md")
                 if p.name not in ("README.md", "ROADMAP.md")]
        self.assertTrue(files)
        missing = [str(p.relative_to(ROOT)) for p in files if "book/" not in p.read_text(encoding="utf-8")]
        self.assertEqual(missing, [], f"这些专题页没有回链到 book/：{missing[:8]}")

    def test_timelines_are_navigation(self):
        files = sorted((ROOT / "docs" / "timelines").glob("*.md"))
        self.assertTrue(files)
        for p in files:
            text = p.read_text(encoding="utf-8")
            self.assertIn("book/", text, f"{p} 应当链接到主线正文")


if __name__ == "__main__":
    unittest.main(verbosity=2)

class EntryBoundaries(unittest.TestCase):
    """条目内部可以用 `##` 组织文章；分组标题仍然分隔条目。"""

    SAMPLE = """# 示例章节

## 第一组

### 文章型条目

```meta
id: t-article
status: complete
```

开头一段话，说明这篇在回答什么问题，长度足够。

## 一个文章小节

小节里的正文，说明判断步骤。

## 另一个文章小节

继续写。

### 旧格式条目

```meta
id: t-legacy
status: complete
```

- 一句话：
  旧格式的写法。

## 第二组

### 第三篇

```meta
id: t-third
status: complete
```

正文。
"""

    def test_group_headings_split_entries(self):
        segs = [s for s in M.split_entries(self.SAMPLE) if s["kind"] == "entry"]
        self.assertEqual([s["title"] for s in segs],
                         ["文章型条目", "旧格式条目", "第三篇"])

    def test_article_sections_stay_inside_entry(self):
        seg = next(s for s in M.split_entries(self.SAMPLE)
                   if s["kind"] == "entry" and s["title"] == "文章型条目")
        body = "\n".join(seg["lines"])
        self.assertIn("## 一个文章小节", body)
        self.assertIn("## 另一个文章小节", body)
        self.assertEqual(seg["group"], "第一组")

    def test_group_is_taken_from_heading(self):
        segs = [s for s in M.split_entries(self.SAMPLE) if s["kind"] == "entry"]
        self.assertEqual([s["group"] for s in segs], ["第一组", "第一组", "第二组"])
