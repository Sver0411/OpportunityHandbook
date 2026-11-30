# -*- coding: utf-8 -*-
"""Canonical IA：正文来源目录与覆盖校验的事实源。

格式（缩进表示层级，`@` 后面是目标）：
    @e:<entry_id>   正文条目（位于 book/）
    @d:<location>   文档（位于 docs/，可带 #anchor）
    @n:<entry_id>   需要新建的正文条目

此目录保留章节来源与顺读关系；读者侧唯一目录由 reader_navigation.py 重组生成。
两者与 Markdown 文件结构解耦，均保留已发布的正文地址。
"""

# 一级栏目编号与标题（顺序即导航顺序）
TREE = """
00 从这里开始
  这本指南怎么用 @n:guide-how-to-use
  人生并不是只有一条标准路线 @n:guide-no-single-path
  怎么判断一个选择值不值得 @n:judge-worth-it
  怎么比较两个完全不同的机会 @e:judge-compare-two-opportunities
  什么东西值得长期积累 @n:judge-long-term-accumulation
  什么叫机会成本 @e:judge-opportunity-cost
  什么叫可验证成果 @e:judge-verifiable-outcomes
  什么叫未来选择权 @n:judge-optionality
  什么样的失败值得承担 @e:judge-failure-worth-it
  起点不平等怎么算清楚 @e:judge-starting-line
  不知道自己想做什么时怎么办 @e:start-when-no-direction
  信息不够时怎么决定 @e:decide-under-uncertainty
  什么时候该止损 @e:decide-when-to-stop
  半年一次的复盘怎么做 @e:decide-periodic-review

01 先决定下一步往哪里走
  认识你面前的几条主要路线
    继续读书 @e:paths-continue-study-default
    直接工作 @e:paths-direct-work
    职业教育与技能路线 @e:paths-vocational-and-trades
    海外发展 @e:paths-overseas
    参军与公共服务 @e:paths-military
    考公、选调与事业单位 @e:paths-public-sector
    进入体制之后的发展怎么看 @e:public-sector-growth
    体制内怎么积累可迁移能力 @e:public-sector-transferable
    军队文职 @e:civil-military-civilian
    社区工作者、辅警与网格员 @e:grassroots-community-jobs
    Gap Year @e:paths-gap-year
    自由职业 @n:paths-freelance
    创业 @n:paths-startup

  给自己保留退路
    为什么不要过早把路线锁死 @n:optionality-why-not-lock
    哪些能力可以跨路线使用 @n:optionality-transferable
    走错以后怎么切换 @e:paths-switching-between-paths
  选学校与选专业
    学校和专业哪个更重要 @n:choose-school-vs-major
    城市要不要纳入选择 @n:choose-city
    兴趣应该占多大比重 @n:choose-interest-weight
    就业前景应该怎么看 @n:choose-job-outlook
    高中选科怎么选 @e:choose-highschool-subjects
    转专业 @n:choose-change-major
    辅修与双学位 @n:choose-minor-double-degree
    如果第一次选择不理想怎么办 @n:choose-major-mismatch
  高考的几条通道
    高考不只是统招：先看有哪几条通道 @e:gaokao-channels-overview
    强基计划与综合评价 @e:gaokao-qiangji-zongping
    三大专项计划 @e:gaokao-special-programs
    公费师范、优师计划与免费医学定向 @e:gaokao-free-tuition
    军校、警校与定向培养军士 @e:gaokao-military-police
    艺考与体育单招 @e:gaokao-art-sports
    按位次填志愿 @e:gaokao-volunteer-ranking
  专科与职业教育
    专科毕业后的主要出口 @n:vocational-outcomes
    专升本 @e:study-zhuanshengben
    职业本科 @n:vocational-undergraduate
    学徒制与技能路线 @n:apprenticeship
    技能型职业的发展空间 @n:trades-career-room
    中职与专科阶段有哪些资助 @e:vocational-subsidy
    中职毕业后的升学路怎么走 @e:vocational-exam-path
  中职与专科阶段的探索与作品 @d:book/01-先决定下一步往哪里走
    中职阶段怎么试出自己想做什么 @e:vocational-explore
    中职与专科阶段能拿出什么作品 @e:vocational-portfolio
  家庭经济与教育成本
    学费与生活费 @n:education-tuition-living
    奖助学金 @e:funding-scholarship-system
    助学贷款 @e:funding-student-loan
    为教育投入多少钱才合理 @n:education-cost-budget
  家庭沟通与支持 @d:book/01-先决定下一步往哪里走
    怎么和父母沟通升学与职业选择 @e:family-talk
    家里需要你出钱时怎么安排 @e:care-family-budget
  不走常规的几条路 @d:book/01-先决定下一步往哪里走
    手艺人自己接活：从雇员到接活 @e:paths-trades-own-business
    返乡与县域生活 @e:paths-return-home
    公益与公共服务方向 @e:paths-public-interest
    国际组织与 NGO @e:international-org-careers
    打工度假 @e:working-holiday
  没有资源时怎么起步 @d:book/01-先决定下一步往哪里走
    家里第一个上大学或进大厂的人怎么找规则 @e:first-gen-navigate
    没有资源时怎么积累关系 @e:build-social-capital
  专科生的上升通道 @d:book/01-先决定下一步往哪里走
    专科生有哪几条上升通道 @e:vocational-pathways
    怎么按现在的分数和状态排序 @e:zsb-channel-sorting

02 在学校里先把基础打好
  学业
    GPA 与排名到底重要吗 @n:gpa-matters
    挂科会带来什么影响 @n:failing-courses
    专业课应该学到什么程度 @n:coursework-depth
    通识课有没有价值 @n:general-education-value
    学业、实践和生活怎么平衡 @n:study-life-balance
  开始认识真实世界
    怎么了解一个行业 @n:understand-industry
    怎么了解一个岗位 @n:understand-role
    招聘 JD 应该怎么看 @n:read-jd
    怎么找到真实从业者 @n:find-practitioners
    不知道方向时怎么低成本试错 @e:explore-low-cost-experiments
  通用能力
    信息检索 @n:skill-information-retrieval
    设备与文件的整理与备份 @e:digital-device-and-files
    个人公开痕迹怎么管理 @e:digital-online-identity
    写作 @n:skill-writing
    表达与演讲 @n:skill-presentation
    沟通协作 @n:skill-collaboration
    数据能力 @n:skill-data
    项目管理 @n:skill-project-management
    AI 与数字工具 @n:skill-ai-tools
  专业技能
    什么技能值得学 @e:skill-what-to-learn
    怎么从岗位要求反推技能 @n:skill-reverse-engineer
    学课程还是直接实践 @n:skill-course-or-practice
    怎么判断自己真的掌握了 @n:skill-mastery-check
  英语与其他语言 · 判断层
    英语为什么仍然重要 @e:skill-english
    四六级与校内英语 @n:english-cet
    IELTS / TOEFL / TOEIC @n:english-standardized-tests
    第二外语 @n:skill-second-language
    如果以后可能留学，什么时候准备 @n:language-timing-for-abroad
  证书
    哪些证书值得考 @e:certificate-what-is-worth-it
    法定准入型证书 @e:skill-occupational-certificates
    行业认证 @e:skill-industry-certification
    厂商认证 @n:certificate-vendor
    不要为了证书而考证 @n:certificate-not-for-certificates
  校内资源与规则
    图书馆与数据库怎么用 @e:campus-library-and-databases
    实验室、机房与设备怎么申请用 @e:campus-labs-and-equipment
    综测、第二课堂与实践学分怎么核 @e:campus-credit-rules
    辅导员、班主任与教务：谁管什么 @e:campus-staff-roles
    入党与学生干部 @e:campus-party-and-leadership
    校际交换与联合培养 @e:campus-exchange-programs

03 做项目、打比赛、进实验室
  项目与作品
    什么才算真正的项目 @e:project-what-is-real
    教程项目有没有价值 @e:project-tutorial
    第一个个人项目怎么开始 @e:project-personal
    团队项目 @e:project-team
    作品集 @e:project-portfolio
    Demo 要做到什么程度 @n:project-demo
    数据、测试和指标 @n:project-data-test-metrics
    真实用户与反馈 @n:project-users-feedback
  竞赛
    要不要参加比赛 @n:competition-should-i-join
    什么比赛值得参加 @e:competition-what-worth-joining
    奖项和过程哪个更重要 @e:competition-award-vs-process
    学科竞赛 @e:competition-mathematical-modeling
    工程竞赛 @n:competition-engineering
    编程与数据竞赛 @e:competition-programming-contest
    商业与创业竞赛 @n:competition-business
    设计与创作竞赛 @n:competition-design-creative
    职业技能竞赛 @n:competition-vocational-skills
  科研初体验
    科研到底是什么 @e:research-what-is-research
    哪些人值得接触科研 @e:research-who-suits
    怎么找到第一次科研机会 @e:research-undergrad-start
    怎么找导师 @e:research-find-supervisor
    怎么判断一个实验室 @e:research-choosing-a-lab
    怎么判断自己是否喜欢科研 @n:research-do-i-like-it
  开源与公共贡献
    什么是开源贡献 @n:opensource-what-is
    第一次贡献怎么开始 @e:opensource-first-contribution
    Issue：一个问题从提出到关闭 @e:project-issue-pr
    PR：一次可以被验证的贡献 @n:opensource-pr
    文档要写到什么程度 @n:project-documentation
    代码评审：怎么提意见、怎么被评 @n:project-code-review
    维护者：接手一个项目之后 @e:project-maintainer
  社群与活动
    社团有没有价值 @n:community-club-value
    专业协会 @n:community-professional-association
    Student Chapter：校内分会怎么用 @e:community-student-chapter
    志愿活动 @e:paths-volunteering
    Meetup：一次线下活动怎么参加才有用 @n:community-meetup
    怎么从“参加”变成真正的贡献 @n:community-from-join-to-contribute
    学生会、班委与学生工作值不值得做 @e:community-student-org
    校内活动与讲座怎么用 @e:community-campus-events
  实习准备
    实习有什么用 @e:internship-worth-it
    什么时候开始找第一段实习 @e:internship-types
    没经验怎么找实习 @e:internship-how-to-find
    实习和项目怎么选 @n:internship-vs-project
    实习和科研怎么选 @n:internship-vs-research
    怎么判断一段实习值不值得 @e:internship-remote

04 升学、就业还是出国
  先决定主线
    升学还是工作 @n:fork-study-or-work
    国内还是海外 @n:fork-home-or-abroad
    科研还是产业 @n:fork-research-or-industry
    可以同时准备几条路线 @n:fork-parallel-tracks
    怎么设置主线和备选 @n:fork-main-and-backup
  国内升学
    读研值不值得 @e:grad-school-worth-it
    保研 @e:study-baoyan
    考研 @e:study-kaoyan
    保研和考研怎么选 @e:baoyan-vs-kaoyan
    学硕和专硕 @e:study-academic-vs-professional
    跨专业 @e:study-cross-major
    选学校 @n:study-choose-school
    选导师 @n:study-choose-supervisor
    复试要不要准备 @e:study-second-round-interview
    调剂值不值得 @e:study-transfer-adjustment
    二战值不值得 @e:study-retake-exam
  海外升学
    留学值不值得 @e:overseas-is-it-for-me
    国家和地区怎么选 @n:overseas-choose-country
    授课型与研究型 @e:overseas-taught-vs-research-master
    GPA @n:overseas-gpa
    语言与标化考试 @e:overseas-admission-tests
    留学申请推荐信 @e:overseas-recommendation-letters
    SOP / PS @e:overseas-sop-ps
    Research Proposal @e:overseas-research-proposal
    联系教授 @e:overseas-contacting-professors
    奖学金与 Funding @e:overseas-funding
    留学总成本 @e:overseas-total-cost
    留学在读期间怎么用 @e:overseas-during-study
  深入科研
    RA：进实验室的第一份真实工作 @n:research-ra
    暑研 @e:research-summer-program
    Research Internship：八到十二周做出一件事 @e:overseas-research-internship
    文献阅读 @e:research-literature-reading
    研究问题 @e:research-question
    实验与数据 @n:research-experiment-data
    论文写作 @e:research-writing-and-submission
    期刊分区与影响因子怎么看 @e:research-venue-tiers
    学术会议 @n:research-conference
    论文算不算发表，署名怎么算 @e:research-publication-credit
    科研推荐信怎么写 @n:research-recommendation-letter
  读研期间怎么用这两年 @d:book/04-升学、就业还是出国
    读研这两年怎么用 @e:master-use-two-years
    读研期间实习和论文怎么安排 @e:master-internship-vs-paper
  读博与博士毕业 @d:book/04-升学、就业还是出国
    读博期间该积累什么 @e:phd-during-plan
    博士毕业后的出口怎么比较 @e:phd-career-paths
    延期、换方向还是退出 @e:phd-delay-or-quit
  实习进一步升级
    日常实习 @n:internship-daily
    实习协议与实习权益 @e:internship-agreement-rights
    暑期实习 @n:internship-summer
    Off-cycle 实习：错峰找实习 @e:internship-off-cycle
    留用实习 @e:internship-return-offer
    海外实习 @e:internship-overseas
    科研实习：和普通实习有什么区别 @e:internship-research-intern
  资助
    Scholarship：奖学金在看什么 @n:funding-scholarship
    Fellowship：带义务的资助 @e:funding-fellowship-grant
    Grant：项目经费怎么申请 @n:funding-grant
    Stipend：按月发的生活费 @e:funding-stipend
    Fee Waiver：申请费与学费减免 @e:funding-fee-waiver
    Travel Grant：开会差旅的钱 @e:funding-travel-and-conference-grant
    怎么找全额资助机会 @e:funding-full-funding

05 备考与应试
  四六级怎么准备 @d:book/05-备考与应试
    四六级分项怎么练：哪部分提分性价比最高 @e:cet-section-training
    四六级报名与考试流程 @e:cet-apply-process
  四六级分数的用途与校内规定 @d:book/05-备考与应试
    四六级分数在各场景的用途对照 @e:cet-score-usage
    校内规定说不过就不给毕业，怎么办 @e:cet-school-requirement
  留学语言考试怎么准备 @d:book/05-备考与应试
    雅思还是托福：按目标项目倒推，不按难度选 @e:lang-test-choice
    小分不达标、成绩复议与二刷 @e:lang-test-score-issues
  专升本怎么准备 @d:book/05-备考与应试
    统招专升本与成人教育怎么选 @e:zsb-path-choice
    专升本报名到录取的完整流程 @e:zsb-apply-process
    上岸之后两年怎么用 @e:zsb-after-admission
  考研择校与信息透明度 @d:book/05-备考与应试
    怎么判断压分与信息透明度 @e:kaoyan-school-picking
    考研怎么定目标校：择校的操作步骤 @e:kaoyan-choose-school-steps
  考研科目复习与专业课 @d:book/05-备考与应试
    数学一还是数学二、数学三怎么选 @e:kaoyan-math-track
    英语怎么准备：长线科目与阅读为核心 @e:kaoyan-english
    政治怎么复习：什么时候开始、怎么分配 @e:kaoyan-politics
    专业课怎么准备：什么时候开始、怎么找真题 @e:kaoyan-major-studies
  考研报名、初试与复试 @d:book/05-备考与应试
    考研报名与初试：九个环节和它们的卡点 @e:kaoyan-apply-process
    复试前两周的准备安排 @e:kaoyan-retest-schedule
    拟录取之后到入学要办的事 @e:kaoyan-after-admission
  考研调剂与二战 @d:book/05-备考与应试
    调剂系统怎么操作：从开放到确认 @e:kaoyan-adjustment-system
    二战该不该打：复盘、止损与三条替代方案 @e:kaoyan-retake-decision
    二战这一年怎么安排 @e:kaoyan-retake-year
  考公与考编怎么准备 @d:book/05-备考与应试
    岗位表怎么读 @e:exam-job-table
    从报名到上岸的完整流程 @e:exam-apply-to-onboard
    应届身份与基层年限怎么算 @e:exam-fresh-grad-and-years
  笔试：行测与申论 @d:book/05-备考与应试
    行测怎么准备 @e:exam-xingce
    申论怎么准备 @e:exam-shenlun
  面试与后续环节 @d:book/05-备考与应试
    结构化面试怎么准备 @e:exam-structured-interview
    无领导小组讨论怎么应对 @e:exam-leaderless-discussion
    体检与考察（政审）要注意什么 @e:exam-medical-and-review
    上岸之后的试用期与服务期 @e:exam-after-onboard
  事业单位与基层项目 @d:book/05-备考与应试
    事业单位考试怎么选 @e:exam-public-institution
    三支一扶、西部计划、特岗教师：政策怎么核 @e:exam-grassroots-programs

06 从学校走向第一份工作
  校招是怎么运作的
    提前批 @n:recruit-early-batch
    秋招 @e:campus-recruiting-timeline
    春招 @n:recruit-spring
    补录 @n:recruit-supplement
    内推 @e:job-hunting-referral
  找岗位
    公司官网 @n:job-channel-company-site
    招聘平台 @n:job-channel-platform
    校友与内推 @n:job-channel-alumni
    招聘会 @n:job-channel-fair
    怎么看招聘 JD @n:job-read-jd
  简历与作品
    简历怎么写 @e:job-hunting-resume
    项目经历怎么写 @n:resume-projects
    实习经历怎么写 @n:resume-internship
    科研经历怎么写 @n:resume-research
    竞赛经历怎么写 @n:resume-competition
    作品集 @n:resume-portfolio
  笔试与面试
    在线测评 @e:job-hunting-written-test
    专业面 @e:job-hunting-interview
    技术面 @n:interview-technical
    Case Interview @n:interview-case
    行为面 @n:interview-behavioral
    HR 面 @n:interview-hr
  Offer
    Offer 怎么比较 @e:offer-comparison
    薪资和总包怎么看 @n:offer-total-comp
    股票与奖金 @n:offer-equity-bonus
    谈薪 @e:job-hunting-salary-negotiation
    三方 @e:job-hunting-tripartite-agreement
    背调 @e:job-hunting-background-check
    毁约 @n:offer-renege
  入职前的核实 @d:book/06-从学校走向第一份工作
    怎么判断一家公司值不值得去 @e:employer-due-diligence
    从签约到报到的清单 @e:offer-to-onboarding-checklist
  第一份工作
    第一份工作最应该换回什么 @e:first-job-what-to-trade-for
    大公司还是小公司 @e:first-job-big-vs-small
    国企、民企还是外企 @e:first-job-company-types
    行业还是岗位 @e:first-job-role-vs-industry
    城市还是机会 @e:first-job-city
    工资还是成长 @e:first-job-pay-vs-growth
  毕业前后的衔接 @d:book/06-从学校走向第一份工作
    应届生身份到底值什么 @e:fresh-grad-status
    毕业到入职之间的几个月怎么用 @e:graduation-to-job-gap
  如果没有顺利进入下一站
    长期找不到工作怎么办 @e:job-hunting-long-search
    要不要降低岗位要求 @n:job-lower-requirements
    要不要换城市 @n:job-change-city
    要不要继续升学 @n:job-or-further-study
    空窗期怎么处理 @n:job-gap-period
    第一次选择错了怎么办 @n:job-first-choice-wrong
    被裁或失业后怎么走 @e:after-layoff
  失败之后 @d:book/06-从学校走向第一份工作
    失败之后怎么复盘 @e:recover-failure-review
    怎么讲一次失败 @e:recover-tell-your-story

07 从新人到能独立负责
  刚进入职场
    怎么度过试用期 @n:work-probation
    怎么真正学会一份工作 @n:work-learn-the-job
    怎么理解业务 @n:work-understand-business
    怎么和直属领导合作 @n:work-with-manager
    怎么找职场 Mentor @e:find-workplace-mentor
  从执行到独立负责
    Ownership：从「做完」到「负责到底」 @n:work-ownership
    怎么承担更大的项目 @n:work-bigger-projects
    怎么证明自己的成果 @n:work-prove-results
    怎么积累业务影响 @n:work-business-impact
    怎么记录职业成果 @n:work-record-achievements
    和同事或上级起了冲突怎么办 @e:workplace-conflict
  工作后的学习与外部投入 @d:book/07-从新人到能独立负责
    下班后的时间该投到哪里 @e:work-after-hours-investment
    技能还要不要继续学 @e:work-learn-skills
    工作后考证 @n:work-certificates
    工作后学语言 @n:work-learn-language
    在职提升学历的钱和时间怎么算 @e:work-parttime-study-cost
    工作后做个人项目 @n:work-side-project
    工作后做开源 @n:work-open-source
    工作后重新读书 @e:work-study-again
    工作后参加比赛和评比值不值 @e:work-competition-value
    怎么把行业信息变成判断力 @e:work-industry-judgment
  建立行业关系
    Networking：怎么建立能用得上的关系 @e:community-networking
    专业社群 @n:community-professional-group
    当 Mentor：怎么带人不越界 @n:work-mentor-role
    组织者：把一场活动从想法办到落地 @n:community-organizer
    讲者：把做过的事讲成别人能用的内容 @n:community-speaker
    评审：怎么给别人的工作提意见 @n:community-reviewer
    行业影响力 @e:community-industry-influence
  海外工作 @d:book/07-从新人到能独立负责
    海外工作第一年要处理什么 @e:overseas-work-first-year
    海外工作的合同、签证与税务 @e:overseas-work-contract
    海外几年之后怎么决定回不回国 @e:overseas-work-return
  第一次重新选择
    什么时候适合第一次跳槽 @e:career-job-hopping
    什么情况下应该留下 @n:work-when-to-stay
    内部转岗 @n:work-internal-transfer
    工作后读研 @n:work-grad-school-after-work
    海外工作 @n:work-overseas-job

08 晋升、跳槽还是转行
  晋升
    Senior 意味着什么 @e:career-senior-ic-track
    晋升标准 @n:promotion-criteria
    晋升材料 @e:career-promotion-package
    怎么证明影响力 @e:career-influence
    长期不晋升怎么办 @n:promotion-stalled
  专家路线
    专业深度 @n:track-ic-depth
    跨团队影响 @n:track-ic-cross-team
    行业影响 @n:track-ic-industry
    Staff / Principal 等角色 @n:track-staff-principal
  资深阶段：技能与收入 @d:book/08-晋升、跳槽还是转行
    技能过时了怎么补 @e:career-skill-decay
    资深阶段的收入结构怎么安排 @e:career-income-mix
  管理路线
    第一次带人 @n:mgmt-first-team
    Team Lead：第一次带一个小组 @n:mgmt-team-lead
    Manager：管理岗到底换走了什么 @e:career-management-track
    招聘 @n:mgmt-hiring
    绩效 @n:mgmt-performance
    技术还是管理 @n:mgmt-ic-or-manager
  跳槽
    为什么跳 @n:hop-why
    什么时候跳 @n:hop-when
    平薪跳槽 @n:hop-same-pay
    涨薪跳槽 @n:hop-higher-pay
    换行业 @n:hop-change-industry
    换城市 @n:hop-change-city
  转行
    转行前先判断什么 @n:switch-before-decide
    为什么不要清零过去经历 @e:career-change-keep-capital
    可迁移技能 @e:career-transferable-capital
    可迁移行业经验 @n:switch-transferable-domain
    Bridge：转行用的过渡岗位 @e:career-bridge-opportunity
    Side Project：为转行做的项目 @n:switch-side-project
    降薪转行 @e:career-pay-cut-transition
    职业中断后重新进入职场 @n:career-break-return
    第二职业 @n:second-career
  转行期的钱与关系 @d:book/08-晋升、跳槽还是转行
    转行期的钱怎么安排 @e:career-change-cashflow
    转行时怎么重建行业关系 @e:career-change-network
  照护与职业节奏 @d:book/08-晋升、跳槽还是转行
    照护责任怎么和职业安排共存 @e:care-family-role
    父母生病时的决策与分工 @e:care-elder-medical
  再次进入教育体系
    工作后读硕士 @n:edu-master-after-work
    MBA / MPA 等职业学位 @n:edu-mba-mpa
    第二硕士 @n:edu-second-master
    博士 @e:research-phd-worth-it
    海外教育 @n:edu-abroad-again
  职业中段与年龄 @d:book/08-晋升、跳槽还是转行
    30 岁前后这三年怎么布局 @e:career-thirties-layout
    40 岁以后怎么规划工作 @e:career-after-40
    中年重新开始前先算什么 @e:career-midlife-reset
    再次不知道方向时怎么办 @n:direction-again

09 自由职业、副业与创业
  自由职业
    怎么开始 @e:startup-freelance
    找客户 @n:freelance-clients
    定价 @n:freelance-pricing
    合同 @n:freelance-contract
    收入稳定性 @n:freelance-stability
    自由职业的成本结构与定价底线 @e:freelance-cost-structure
    客户太集中怎么办 @e:freelance-client-concentration
    自由职业的第一年怎么活下来 @e:freelance-first-year
  副业
    什么副业值得做 @e:startup-side-project
    接单 @n:side-gig-orders
    咨询 @n:side-consulting
    内容创作 @n:side-content
    独立开发 @e:startup-indie-hacker
    小生意 @n:side-small-business
  创业
    创业前应该验证什么 @e:startup-validate-before-quit
    MVP @n:startup-mvp
    第一批用户 @n:startup-first-users
    商业模式 @n:startup-business-model
    孵化器：它给什么、值不值得进 @n:startup-incubator
    加速器：股权与条款怎么看 @n:startup-accelerator
    融资 @e:startup-funding
    副业转主业 @e:side-project-to-main-business

10 钱与生活基本盘
  拿到钱的第一年
    第一份合同的薪资结构怎么读 @e:money-offer-pay-structure
    第一个月的工资怎么分配 @e:money-first-salary-split
    应急金该留多少 @e:money-emergency-fund
    钱不知道去哪了怎么办 @e:money-spending-audit
    租房的钱怎么算清楚 @e:money-rent-and-deposit
  社保、公积金与税
    社保到底保什么 @e:money-social-insurance
    公积金怎么用 @e:money-housing-fund
    个税与专项附加扣除怎么填 @e:money-tax-basics
  保险与风险
    该买与不该买的保险 @e:money-insurance-basics
    负债与征信：先还哪一笔 @e:money-debt-and-credit
    大额支出怎么决策 @e:money-big-purchase
  家庭与共同财务
    给家里的钱怎么安排 @e:money-supporting-family
    借出去的钱与担保：怎么答应、怎么拒绝 @e:money-lending-and-guarantee
    两个人一起管钱：共同生活的财务安排 @e:money-couple-finance
11 身体与心理的可持续性
  节奏与身体
    长期高强度怎么不垮 @e:health-sustainable-pace
    睡眠与久坐：能改的三件事 @e:health-sleep-and-sitting
    精力怎么分配：一周精力预算 @e:health-energy-budget
  运动与身体能力
    怎么把运动变成习惯 @e:health-exercise-habit
    体测与体育课：毕业与评优的硬条件 @e:health-fitness-test
    运动损伤与恢复 @e:health-sports-injury
  心理与求助 @d:book/11-身体与心理的可持续性
    情绪持续不好时找谁 @e:health-mental-support
    日常怎么维护心理状态 @e:health-mental-habits
    第一次咨询或就诊：从预约到判断有没有用 @e:health-therapy-first-time
  生病与照护自己 @d:book/11-身体与心理的可持续性
    什么时候该去看医生，而不是再扛一周 @e:health-when-to-see-doctor
    体检怎么选、医保怎么用 @e:health-checkup-and-insurance
    长期用药与定期复查怎么安排 @e:health-chronic-care
    看病的时间与钱怎么安排 @e:health-care-process
  照护家人 @d:book/11-身体与心理的可持续性
    照顾家人的同时怎么不把自己搭进去 @e:health-caregiver-load
12 避坑
  升学与留学
    保录取、内部名额与包过 @e:trap-guaranteed-admission
  求职与实习
    收费实习与付费科研 @e:trap-fake-internships-and-paid-research
  科研、竞赛与证书
    科研 @e:trap-predatory-journals
    竞赛 @e:trap-paid-competitions
    证书与培训 @e:trap-certificate-hoarding
  项目、创业与副业
    项目与履历 @e:trap-collecting-courses-and-half-projects
    创业与副业 @n:trap-startup-side-gig
    把 AI 当替身 @e:trap-ai-shortcut
  信息差与话术
    信息差、机会焦虑与从众 @e:trap-information-asymmetry
    只听得建议、拿不到资源 @e:trap-survivor-advice
  钱、健康与法律
    付费理财课与「带你投资」 @e:trap-money-course
    体检套餐升级与「免费加项」 @e:trap-checkup-upsell
    付费法律咨询与「包追回」 @e:trap-paid-legal-service
13 专题手册
  升学与申请 @d:book/13-专题手册#升学与申请
    选校：从几十个项目到申请列表 @d:docs/admissions/选校与短名单
    推荐信：怎么拿到一封有力的信 @d:docs/admissions/推荐信
    SOP / PS：从空洞到具体 @d:docs/admissions/个人陈述改写
    Research Proposal 逐段拆解 @d:docs/admissions/研究计划拆解
    复试与申请面试 @d:docs/admissions/复试与申请面试
    奖学金与资助 @d:docs/manuals/奖学金与资助
    全额资助到底怎么找、怎么看、怎么比较 @d:docs/funding/全额资助与资金包
    港澳升学与内地读研 @d:docs/admissions/港澳升学与内地读研
  科研 @d:book/13-专题手册#科研
    科研手册 @d:docs/manuals/科研手册
    如何提出 Research Question @d:docs/research-deep/研究问题的提出
    Baseline 怎么设计 @d:docs/research-deep/Baseline设计
    Ablation 怎么设计 @d:docs/research-deep/消融实验
    实验设计：变量、对照与统计 @d:docs/research-deep/实验设计进阶
    数据管理与可复现性 @d:docs/research-deep/数据与可复现
    读论文的高级方法 @d:docs/research-deep/论文精读方法
    Peer Review 与 Rebuttal @d:docs/research-deep/同行评审与回复
    科研失败案例：从数据泄漏到缩小主张 @d:docs/research-deep/科研失败案例
    实验设计与数据 @d:docs/research/实验设计与数据
    文献阅读与综述 @d:docs/research/文献阅读与综述
    论文写作与投稿 @d:docs/research/论文写作与投稿
    期刊与会议分级：SCI、分区与影响因子 @d:docs/research/期刊与会议分级
    版面费与开放获取：钱、版权与能不能公开 @d:docs/research/版面费与开放获取
    联系导师与套磁 @d:docs/research/联系导师与套磁
  竞赛 @d:book/13-专题手册#竞赛
    竞赛手册 @d:docs/manuals/竞赛手册
    竞赛组队与分工 @d:docs/competition-playbooks/组队与分工
    读规则与评分函数 @d:docs/competition-playbooks/读规则与评分函数
    赛期时间分配与版本管理 @d:docs/competition-playbooks/时间分配与版本管理
    Demo、路演与答辩 @d:docs/competition-playbooks/Demo与路演答辩
    赛后整理与复用 @d:docs/competition-playbooks/赛后整理
    学科竞赛专题 @d:docs/competitions/学科竞赛
    数据与 AI 竞赛专题 @d:docs/competitions/数据与AI竞赛
    商业与创业竞赛专题 @d:docs/competitions/商业与创业竞赛
    Hackathon 与 Game Jam @d:docs/competitions/Hackathon与GameJam
  项目与作品 @d:book/13-专题手册#项目与作品
    项目与作品手册 @d:docs/manuals/项目与作品手册
    项目选题与问题定义 @d:docs/projects/选题与问题定义
    从教程 Demo 到真正作品 @d:docs/projects/从教程到作品
    MVP 与范围控制 @d:docs/projects/MVP与范围控制
    工程项目的测试、指标与证据 @d:docs/projects/测试与指标体系
    日志、可观测性与故障分析 @d:docs/projects/日志与故障分析
    README 的技术写作（三档对比） @d:docs/projects/README对比
    Demo 怎么做（30 秒 / 2 分钟 / 面试 / 比赛） @d:docs/projects/Demo制作
    项目如何写进简历与面试（5 组 Before / After） @d:docs/projects/项目写进简历
    项目类型专项：什么证据才算做得好 @d:docs/projects/项目类型专项
  开源 @d:book/13-专题手册#开源
    开源手册 @d:docs/manuals/开源手册
    如何读一个大型代码库 @d:docs/open-source/读大型代码库
    Code Review 怎么做（给与被给） @d:docs/open-source/评审与合并
    Maintainer、Release 与项目治理 @d:docs/open-source/维护者与治理
    第一个 Issue 怎么写 @d:docs/open-source/第一个Issue
    第一次 PR：从发现到合并 @d:docs/open-source/第一个PR
    怎么找 Good First Issue（以及为什么常常找不到） @d:docs/open-source/GoodFirstIssue
  学习与数字生活 @d:book/13-专题手册#学习与数字生活
    技能学习手册 @d:docs/manuals/技能学习手册
    从零学一项技术（三种类型） @d:docs/learning/从零学一项技术
    如何读官方文档 @d:docs/learning/读官方文档
    如何 Debug：从现象到根因 @d:docs/learning/调试方法
    如何判断自己真的掌握 @d:docs/learning/掌握程度的判断
    用 AI 学习与工作 @d:docs/learning/用AI学习与工作
    AI 与入门岗位 @d:docs/learning/AI与入门岗位
    AI 辅助的边界 @d:docs/learning/AI辅助的边界
    账号、数据与隐私 @d:docs/learning/账号数据与隐私
  求职 @d:book/13-专题手册#求职
    一份 JD 到底怎么拆 @d:docs/job-search/JD拆解
    简历从差到好（六种背景完整改写） @d:docs/job-search/简历改造
    技术面试全流程 @d:docs/job-search/技术面试
    行为面试：不机械用 STAR @d:docs/job-search/行为面试
    项目面试：从第一句开始的追问链 @d:docs/job-search/项目面试
    求职失败诊断：从 0 回复到 Offer 质量差 @d:docs/job-search/求职漏斗诊断
    Offer、薪酬结构与劳动合同 @d:docs/job-search/Offer与合同
    城市选择与落户 @d:docs/cities/城市选择与落户
  职业成长 @d:book/13-专题手册#职业成长
    入职前 90 天：建立可信度 @d:docs/career-growth/入职前三个月
    如何真正学会一份工作 @d:docs/career-growth/学会一份工作
    如何获得更大的 scope @d:docs/career-growth/扩大责任范围
    晋升：证据、影响与流程 @d:docs/career-growth/晋升材料
    IC 还是 Manager：一个完整人物案例 @d:docs/career-growth/IC与管理路线
    在职跳槽全流程 @d:docs/career-growth/在职跳槽
  人脉与社群 @d:book/13-专题手册#人脉与社群
    社群与行业组织 @d:docs/manuals/社群与行业组织
    怎么联系陌生从业者（含完整对话） @d:docs/networking/联系陌生人
    会议与线下活动：第一次去做什么 @d:docs/networking/会议与线下活动
    关系维护与内推请求 @d:docs/networking/关系维护与内推
    如何给社群做贡献 @d:docs/networking/贡献社群
  证书与语言考试 @d:book/13-专题手册#证书与语言考试
    证书 @d:docs/manuals/证书
    证书值不值得考：六步判断 @d:docs/certifications/判断体系
    证书类型对照：准入 / 等级 / 行业 / 厂商 / 微证书 @d:docs/certifications/类型对照
    证书考试的准备方式 @d:docs/certifications/考试准备
    语言与考试 @d:docs/manuals/语言与考试
  创业与自由职业 @d:book/13-专题手册#创业与自由职业
    创业与自由职业 @d:docs/manuals/创业与自由职业
    找问题与用户访谈 @d:docs/entrepreneurship/找问题与用户访谈
    定价与报价 @d:docs/entrepreneurship/定价与报价
    分销与获客 @d:docs/entrepreneurship/分销与获客
    第一个客户：从发现到复购 @d:docs/entrepreneurship/第一单客户
    现金流、发票与合同边界 @d:docs/entrepreneurship/现金流与合同
    从自由职业到工作室 / 副业到主业 @d:docs/entrepreneurship/从自由职业到工作室
  国家与地区 · 制度与概念 @d:book/13-专题手册#国家与地区-制度与概念
    中国大陆 @d:docs/countries/中国大陆
    中国香港 @d:docs/countries/中国香港
    日本 @d:docs/countries/日本
    韩国 @d:docs/countries/韩国
    新加坡 @d:docs/countries/新加坡
    美国 @d:docs/countries/美国
    加拿大 @d:docs/countries/加拿大
    英国 @d:docs/countries/英国
    欧洲大陆 @d:docs/countries/欧洲大陆
    澳大利亚 @d:docs/countries/澳大利亚
    新西兰 @d:docs/countries/新西兰
  国家与地区 · 申请与操作 @d:book/13-专题手册#国家与地区-申请与操作
    中国大陆 @d:docs/country-playbooks/中国大陆
    中国香港 @d:docs/country-playbooks/中国香港
    日本 @d:docs/country-playbooks/日本
    韩国 @d:docs/country-playbooks/韩国
    新加坡 @d:docs/country-playbooks/新加坡
    美国 @d:docs/country-playbooks/美国
    加拿大 @d:docs/country-playbooks/加拿大
    英国 @d:docs/country-playbooks/英国
    欧洲大陆 @d:docs/country-playbooks/欧洲大陆
    澳大利亚 @d:docs/country-playbooks/澳大利亚
    新西兰 @d:docs/country-playbooks/新西兰
  行业与职业 · 行业概览 @d:book/13-专题手册#行业与职业-行业概览
    技术与工程 @d:docs/careers/技术与工程
    AI 与数据 @d:docs/careers/AI与数据
    制造 @d:docs/careers/制造
    商业与金融 @d:docs/careers/商业与金融
    设计与创意 @d:docs/careers/设计与创意
    医疗健康 @d:docs/careers/医疗健康
    生命科学 @d:docs/careers/生命科学
    教育 @d:docs/careers/教育
    法律与公共事务 @d:docs/careers/法律与公共事务
    科研与高校 @d:docs/careers/科研与高校
    公共服务 @d:docs/careers/公共服务
    技能型职业 @d:docs/careers/技能型职业
  行业与职业 · 具体岗位怎么干 @d:book/13-专题手册#行业与职业-具体岗位怎么干
    软件工程师 @d:docs/career-guides/软件工程师
    前端工程师 @d:docs/career-guides/前端工程师
    后端工程师 @d:docs/career-guides/后端工程师
    嵌入式工程师 @d:docs/career-guides/嵌入式工程师
    硬件工程师 @d:docs/career-guides/硬件工程师
    算法工程师 @d:docs/career-guides/算法工程师
    数据分析师 @d:docs/career-guides/数据分析师
    数据工程师 @d:docs/career-guides/数据工程师
    产品经理 @d:docs/career-guides/产品经理
    测试与质量（QA） @d:docs/career-guides/测试与质量
    运维与 SRE @d:docs/career-guides/运维与SRE
    解决方案工程师 / 售前 @d:docs/career-guides/解决方案与售前
    Forward Deployed Engineer（FDE） @d:docs/career-guides/FDE
    技术支持 / 客户成功 @d:docs/career-guides/技术支持与客户成功
    Research Engineer @d:docs/career-guides/研究工程师
    研究员 / 高校教职 @d:docs/career-guides/研究员与高校教职
    制造业研发 @d:docs/career-guides/制造业研发
    设计师（交互 / 视觉 / 工业） @d:docs/career-guides/设计师
    财务与金融分析 @d:docs/career-guides/财务与金融分析
    咨询 @d:docs/career-guides/咨询
    教师（中小学 / 高校 / 培训） @d:docs/career-guides/教师
    公共部门与事业单位 @d:docs/career-guides/公共部门
    技能型职业（电工 / 焊工 / 护理等） @d:docs/career-guides/技能型职业
    临床医生 @d:docs/career-guides/临床医生
    护士 @d:docs/career-guides/护士
    律师与法务 @d:docs/career-guides/律师与法务
    人力资源（HR） @d:docs/career-guides/人力资源
    销售 @d:docs/career-guides/销售
    运营 @d:docs/career-guides/运营
  权益与制度 @d:book/13-专题手册#权益与制度
    离职、换工作与社保衔接 @d:docs/rights/离职与社保衔接
    劳动合同要看哪些条款 @d:docs/rights/劳动合同要看哪些条款
    被欠薪与劳动仲裁 @d:docs/rights/被欠薪与劳动仲裁
    遇到纠纷找谁：求助顺序 @d:docs/rights/遇到纠纷找谁
    工伤与职业伤害怎么处理 @d:docs/rights/工伤与职业伤害
    竞业限制与保密协议 @d:docs/rights/竞业限制与保密协议
    灵活就业与自缴社保 @d:docs/rights/灵活就业与自缴社保
  参考与来源 @d:book/13-专题手册#参考与来源
    术语表 @d:docs/manuals/术语表
    常用官方来源清单 @d:docs/sources/常用官方来源清单
    官方入口速查：你要办的事去哪办 @d:docs/sources/官方入口速查
    二手来源与识别方法 @d:docs/sources/二手来源与识别方法
    核实记录 @d:docs/sources/核实记录
    怎么读就业质量报告 @d:docs/sources/怎么读就业质量报告
    怎么读报录比与专业就业率 @d:docs/sources/怎么读报录比

14 路径时间线
  中学到本科 @d:book/14-路径时间线#中学到本科
    高中毕业后的选择 @d:docs/timelines/高中到大学
    中职升学 @d:docs/timelines/中职升学时间线
    专升本 @d:docs/timelines/专升本时间线
    本科四年 @d:docs/timelines/本科四年
  升学与考试申请 @d:book/14-路径时间线#升学与考试申请
    保研 @d:docs/timelines/保研时间线
    考研 @d:docs/timelines/考研时间线
    考公 @d:docs/timelines/考公时间线
    留学申请 @d:docs/timelines/留学申请时间线
    留学语言考试 @d:docs/timelines/留学语言考试时间线
    四六级 @d:docs/timelines/四六级时间线
    博士申请 @d:docs/timelines/博士申请时间线
  在读期间 @d:book/14-路径时间线#在读期间
    硕士阶段 @d:docs/timelines/硕士阶段时间线
    博士阶段 @d:docs/timelines/博士阶段时间线
    海外在读与身份转换 @d:docs/timelines/海外在读与身份转换时间线
  科研与实习 @d:book/14-路径时间线#科研与实习
    科研入门 @d:docs/timelines/科研入门时间线
    实习准备 @d:docs/timelines/实习准备时间线
  求职与入职 @d:book/14-路径时间线#求职与入职
    校招 @d:docs/timelines/校招时间线
    银行校招 @d:docs/timelines/银行校招时间线
    国企与央企校招 @d:docs/timelines/国企央企校招时间线
    入职第一年 @d:docs/timelines/入职第一年
  职业发展与权益 @d:book/14-路径时间线#职业发展与权益
    在职学历提升 @d:docs/timelines/在职学历提升时间线
    城市选择 @d:docs/timelines/城市选择时间线
    转行 @d:docs/timelines/转行时间线
    海外工作与签证 @d:docs/timelines/海外工作与签证时间线
    离职与纠纷维权 @d:docs/timelines/离职与纠纷维权
  职业资格与编制 @d:book/14-路径时间线#职业资格与编制
    教师资格与教师编 @d:docs/timelines/教师资格与教师编时间线
    法考与实习律师 @d:docs/timelines/法考与实习律师时间线
    规培与执业医师 @d:docs/timelines/规培与执业医师时间线
    会计与金融证书 @d:docs/timelines/会计与金融证书路径

15 工具与模板
  做决定与盘点 @d:book/15-工具与模板#做决定与盘点
    机会价值判断表 @d:docs/tools/机会价值判断表
    Offer 对比表 @d:docs/tools/Offer对比表
    探索复盘模板 @d:docs/tools/探索复盘模板
    职业资本盘点表 @d:docs/tools/职业资本盘点表
    转行 Bridge Plan @d:docs/tools/转行BridgePlan
  升学与考试 @d:book/15-工具与模板#升学与考试
    导师筛选表 @d:docs/tools/导师筛选表
    联系导师邮件模板 @d:docs/tools/联系导师邮件模板
    留学选校表 @d:docs/tools/留学选校表
    考研择校对比表 @d:docs/tools/择校对比表
    上升通道对比表 @d:docs/tools/上升通道对比表
    四六级备考排期表 @d:docs/tools/四六级备考排期表
    留学语言考试排期表 @d:docs/tools/留学语言考试排期表
    志愿梯度表 @d:docs/tools/志愿梯度表
    新生入学检查表 @d:docs/tools/新生入学检查表
    本科毕设进度表 @d:docs/tools/毕设进度表
    在职学历提升进度表 @d:docs/tools/在职学历提升进度表
    职业资格路径对照表 @d:docs/tools/职业资格路径对照表
    目标院校与专业数据核对表 @d:docs/tools/目标院校与专业数据核对表
  科研 @d:book/15-工具与模板#科研
    Research Question Canvas @d:docs/tools/ResearchQuestionCanvas
    Baseline 与消融设计表 @d:docs/tools/Baseline与消融设计表
    实验记录模板 @d:docs/tools/实验记录模板
    论文精读表（Paper Reading Sheet） @d:docs/tools/论文精读表
    文献地图（Literature Map） @d:docs/tools/文献地图
  求职 @d:book/15-工具与模板#求职
    岗位筛选表 @d:docs/tools/岗位筛选表
    求职追踪表 @d:docs/tools/求职追踪表
    JD 拆解表 @d:docs/tools/JD拆解表
    面试复盘表 @d:docs/tools/面试复盘表
    求职漏斗诊断表 @d:docs/tools/求职漏斗诊断表
    实习协议核对表 @d:docs/tools/实习协议核对表
  做项目与工程 @d:book/15-工具与模板#做项目与工程
    项目设计 Canvas @d:docs/tools/项目设计Canvas
    项目测试计划模板 @d:docs/tools/项目测试计划
    Benchmark 记录表 @d:docs/tools/Benchmark记录表
    技能 Gap 矩阵 @d:docs/tools/技能Gap矩阵
    Failure Log @d:docs/tools/Failure日志
    README 检查表 @d:docs/tools/README检查表
    项目发布检查表 @d:docs/tools/发布检查表
    PR 检查表 @d:docs/tools/PR检查表
  自由职业与协作 @d:book/15-工具与模板#自由职业与协作
    客户沟通与需求确认表 @d:docs/tools/客户沟通表
    自由职业报价单模板 @d:docs/tools/自由职业报价单
  钱、健康与权益 @d:book/15-工具与模板#钱健康与权益
    日常账本与月度预算 @d:docs/tools/日常账本与月度预算
    转行现金流表 @d:docs/tools/转行现金流表
    体检项目对照表 @d:docs/tools/体检项目对照表
    精力预算表 @d:docs/tools/精力预算表
    纠纷证据清单 @d:docs/tools/纠纷证据清单
    时间线检查表 @d:docs/tools/时间线检查表
  规划与作品 @d:book/15-工具与模板#规划与作品
    读博规划表 @d:docs/tools/读博规划表
    职校作品清单 @d:docs/tools/职校作品清单
    毕业与离校清单 @d:docs/tools/毕业与离校清单
    兼职风险检查表 @d:docs/tools/兼职风险检查表
    学籍问题记录表 @d:docs/tools/学籍问题记录表

16 完整案例
  项目与科研 @d:book/16-完整案例#项目与科研
    Case：第一次做真正的项目 @d:docs/cases/第一次做真正项目
    Case：本科生第一次进实验室 @d:docs/cases/本科生第一次科研
    Case：从教程项目到工程作品（三种项目） @d:docs/cases/教程项目到工程作品
    Case：联系导师的完整过程 @d:docs/cases/联系导师
    Case：第一次开源贡献 @d:docs/cases/第一次开源贡献
    Case：第一次投稿被拒 @d:docs/cases/第一次投稿被拒
    Case：第一次用 AI 做项目 @d:docs/cases/第一次用AI做项目
  升学与作品 @d:book/16-完整案例#升学与作品
    Case：留学选校从几十个到一份名单 @d:docs/cases/留学选校
    Case：把一次竞赛变成作品集与简历素材 @d:docs/cases/从竞赛到作品集
    Case：第一次在职读本科 @d:docs/cases/第一次在职读本科
  求职 @d:book/16-完整案例#求职
    Case：第一次找技术实习 @d:docs/cases/第一次找技术实习
    Case：第一次在海外找实习 @d:docs/cases/第一次在海外找实习
    Case：第一次考教师编 @d:docs/cases/第一次考教师编
    Case：两个 Offer 怎么选 @d:docs/cases/两个Offer怎么选
    Case：第一次面试失败之后 @d:docs/cases/第一次面试失败
  工作、钱与权益 @d:book/16-完整案例#工作钱与权益
    Case：第一次转行 @d:docs/cases/第一次转行
    Case：第一次自由职业客户 @d:docs/cases/第一次自由职业客户
    Case：第一次被欠薪 @d:docs/cases/第一次被欠薪
    Case：第一次自己买保险 @d:docs/cases/第一次买保险
  健康 @d:book/16-完整案例#健康
    Case：第一次去看心理科 @d:docs/cases/第一次看心理科

17 操作手册
  入学与毕业 @d:book/17-操作手册#入学与毕业
    Playbook：大学新生入学与第一个月 @d:docs/playbooks/大学新生入学与第一个月
    Playbook：本科毕业论文与毕业设计 @d:docs/playbooks/本科毕业论文与毕业设计
    Playbook：毕业去向与离校手续总清单 @d:docs/playbooks/毕业去向与离校手续总清单
    Playbook：大学生兼职与校园诈骗风险 @d:docs/playbooks/兼职与校园诈骗风险
    Playbook：学籍异常与学校事务申诉 @d:docs/playbooks/学籍异常与学校事务申诉
    Playbook：研究生入学第一个月 @d:docs/playbooks/研究生入学第一个月
    Playbook：家里第一个上大学 @d:docs/playbooks/家里第一个上大学
  项目与开源 @d:book/17-操作手册#项目与开源
    Playbook：第一次做项目 @d:docs/playbooks/第一次做项目
    Playbook：把一项新技术学到「能用」 @d:docs/playbooks/第一次学新技术
    Playbook：第一次开源贡献 @d:docs/playbooks/第一次开源贡献
    Playbook：第一次参加 Hackathon @d:docs/playbooks/第一次参加 Hackathon
  科研 @d:book/17-操作手册#科研
    Playbook：第一次做实验与记录 @d:docs/playbooks/第一次做实验
    Playbook：第一次写论文 @d:docs/playbooks/第一次写论文
    Playbook：第一次联系导师 @d:docs/playbooks/第一次联系导师
  求职 @d:book/17-操作手册#求职
    Playbook：第一次找实习 @d:docs/playbooks/第一次找实习
    Playbook：第一次信息访谈 @d:docs/playbooks/第一次信息访谈
    Playbook：第一次技术面试 @d:docs/playbooks/第一次技术面试
    Playbook：第一次谈薪 @d:docs/playbooks/第一次谈薪
    Playbook：上岸后第一年 @d:docs/playbooks/上岸后第一年
  考试与证书 @d:book/17-操作手册#考试与证书
    Playbook：第一次准备考公笔试 @d:docs/playbooks/第一次准备考公笔试
    Playbook：第一次准备考研 @d:docs/playbooks/第一次准备考研
    Playbook：第一次考四六级 @d:docs/playbooks/第一次考四六级
    Playbook：第一次准备专升本 @d:docs/playbooks/第一次准备专升本
    Playbook：第一次填志愿 @d:docs/playbooks/第一次填志愿
    Playbook：第一次评估证书 @d:docs/playbooks/第一次评估证书
    Playbook：第一次考教师资格证 @d:docs/playbooks/第一次考教师资格证
  资助申请 @d:book/17-操作手册#资助申请
    Playbook：第一次申请资助 @d:docs/playbooks/第一次申请资助
  自由职业 @d:book/17-操作手册#自由职业
    Playbook：第一次接单 @d:docs/playbooks/第一次接单
  合同与权益 @d:book/17-操作手册#合同与权益
    Playbook：第一次核对合同与社保 @d:docs/playbooks/第一次核对合同与社保
    Playbook：第一次处理劳动争议 @d:docs/playbooks/第一次处理劳动争议

18 内容地图
"""
