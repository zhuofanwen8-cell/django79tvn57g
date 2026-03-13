/*
 Navicat Premium Dump SQL

 Source Server         : localhost
 Source Server Type    : MySQL
 Source Server Version : 80042 (8.0.42)
 Source Host           : localhost:3306
 Source Schema         : django79tvn57g

 Target Server Type    : MySQL
 Target Server Version : 80042 (8.0.42)
 File Encoding         : 65001

 Date: 05/03/2026 20:18:04
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for approver
-- ----------------------------
DROP TABLE IF EXISTS `approver`;
CREATE TABLE `approver`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT 'Primary Key',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT 'Creation Time',
  `approver_username` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'Approver Account',
  `password` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'Password',
  `approver_name` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'Approver Name',
  `gender` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Gender',
  `contact_phone` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'Contact Phone',
  `avatar` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL COMMENT 'Avatar',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `approver_username`(`approver_username` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 39 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci COMMENT = 'Approver' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of approver
-- ----------------------------
INSERT INTO `approver` VALUES (31, '2025-02-16 18:50:33', 'Approver Account 1', '123456', 'Approver Name 1', 'Male', '13823888881', 'upload/approver_avatar1.jpg');
INSERT INTO `approver` VALUES (32, '2025-02-16 18:50:33', 'Approver Account 2', '123456', 'Approver Name 2', 'Male', '13823888882', 'upload/approver_avatar2.jpg');
INSERT INTO `approver` VALUES (33, '2025-02-16 18:50:33', 'Approver Account 3', '123456', 'Approver Name 3', 'Male', '13823888883', 'upload/approver_avatar3.jpg');
INSERT INTO `approver` VALUES (34, '2025-02-16 18:50:33', 'Approver Account 4', '123456', 'Approver Name 4', 'Male', '13823888884', 'upload/approver_avatar4.jpg');
INSERT INTO `approver` VALUES (35, '2025-02-16 18:50:33', 'Approver Account 5', '123456', 'Approver Name 5', 'Male', '13823888885', 'upload/approver_avatar5.jpg');
INSERT INTO `approver` VALUES (36, '2025-02-16 18:50:33', 'Approver Account 6', '123456', 'Approver Name 6', 'Male', '13823888886', 'upload/approver_avatar6.jpg');
INSERT INTO `approver` VALUES (37, '2025-02-16 18:50:33', 'Approver Account 7', '123456', 'Approver Name 7', 'Male', '13823888887', 'upload/approver_avatar7.jpg');
INSERT INTO `approver` VALUES (38, '2025-02-16 18:50:33', 'Approver Account 8', '123456', 'Approver Name 8', 'Male', '13823888888', 'upload/approver_avatar8.jpg');

-- ----------------------------
-- Table structure for config
-- ----------------------------
DROP TABLE IF EXISTS `config`;
CREATE TABLE `config`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT 'Primary Key',
  `name` varchar(100) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT 'Config Parameter Name',
  `value` varchar(100) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT 'Config Parameter Value',
  `url` varchar(500) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT 'url',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 4 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci COMMENT = 'Configuration' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of config
-- ----------------------------
INSERT INTO `config` VALUES (1, 'picture1', 'upload/picture1.jpg', NULL);
INSERT INTO `config` VALUES (2, 'picture2', 'upload/picture2.jpg', NULL);
INSERT INTO `config` VALUES (3, 'picture3', 'upload/picture3.jpg', NULL);

-- ----------------------------
-- Table structure for news
-- ----------------------------
DROP TABLE IF EXISTS `news`;
CREATE TABLE `news`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT 'Primary Key',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT 'Creation Time',
  `title` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'Title',
  `introduction` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL COMMENT 'Introduction',
  `category_name` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Category Name',
  `publisher` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Publisher',
  `headportrait` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL COMMENT 'Avatar',
  `clicknum` int NULL DEFAULT 0 COMMENT 'Click Count',
  `clicktime` datetime NULL DEFAULT NULL COMMENT 'Recent Click Time',
  `thumbsupnum` int NULL DEFAULT 0 COMMENT 'Likes',
  `crazilynum` int NULL DEFAULT 0 COMMENT 'Dislikes',
  `storeupnum` int NULL DEFAULT 0 COMMENT 'Collection Count',
  `picture` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'Picture',
  `content` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'Content',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 9 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci COMMENT = 'News' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of news
-- ----------------------------
INSERT INTO `news` VALUES (1, '2025-02-16 18:50:33', 'While Young, You Can Afford to Lose, Be Open-Minded, and Experience', 'In my first year of college, I undoubtedly turned myself into a fat person. Not a huge fat person, but an awkward size between regular obesity and臃肿, 15 pounds heavier than the standard size.于是, my entire college life became a series of \"Butterfly Effect\" movies, with the butterfly weighing 15 pounds', 'Category Name 1', 'Publisher 1', 'upload/news_headportrait1.jpg', 1, '2025-02-16 18:50:33', 1, 1, 1, 'upload/news_picture1.jpg', '<p>In my first year of college, I undoubtedly turned myself into a fat person. Not a huge fat person, but an awkward size between regular obesity and臃肿, 15 pounds heavier than the standard size.于是, my entire college life became a series of \"Butterfly Effect\" movies, with the butterfly weighing 15 pounds.</p><p>  First, I converted to weight loss. I could go the entire day without drinking water, then the next day at noon, consecutively go to three canteens for lunch within an hour, each time having two meat dishes, one vegetable, one tael of rice, and a large bottle of cola, like a person splitting into three binge eaters. Second, because I was either starving like crazy or too full to sleep or eat, I became a night owl, and because I felt邋遢 and ugly and didn\'t want to see people, I skipped many classes. Third, the emptiness from skipping classes made me spend a lot of time online shopping, defeating more than 90% of e-commerce consumers across the country, and forming a deep friendship with the delivery man. Most of what I bought was clothes, but the clothes couldn\'t fit, so I felt ashamed and continued to convert to weight loss. In short, those were my very unhappy years. Because I couldn\'t accept myself, I蜷缩着 and rejected others.</p><p>    I didn\'t know until much later that the brain\'s limbic system used for self-hatred forms in childhood. However, the wisdom to comfort oneself, forgive oneself, and make oneself strong often still doesn\'t exist at the age when we should be mature. Every generation of young people is fragile, sensitive, and easily influenced by others. For the current generation of young people, this challenge is unusually difficult.</p><p> The movie \"The Truman Show\"提出了一个假设以及相应的解答:当一个人活在所有人的窥探之下，他应该怎么办?The answer is: He escapes and gains freedom. However, if everyone lives under everyone\'s prying eyes, how can they escape? This is not a hypothesis, but a reality that is quietly happening. We show our lives on moments, Weibo, tieba, and personal homepages all the time, and at the same time, we spy on others\' lives on the same platforms. We evaluate others all the time, and at the same time, we accept others\' evaluation. \"Personality张扬\" is just a fox fake tiger威的外衣, to cover up the fragility of inferiority and narcissism rising and falling, loving and killing each other. We envy and jealousy others, and also try to修饰 our own lives to make others envy and jealousy. We are too sensitive to others\' opinions and cannot bear a life without \"likes\".</p><p>  The core of social networks lies in \"social\", and the motivation for socializing is because people cannot bear loneliness; the reason why people cannot bear loneliness is because people cannot拷问 themselves. However, one day, we have to stand in front of the mirror and discover that we are not the interesting, lovely, attractive, and capable person we created. So, do you still like the person in the mirror? Or, does the you in the mirror still like yourself? Whether the world praises you, envies you, or loves you is, to some extent, a constantly expanding lie. The key question is whether you are honest enough with yourself and accept the imperfection after honesty.</p><p>   The pain of loss, the pain of rejection, the pain of being hurt, the pain of separation—they lie so conspicuously across the path ahead, making people want to escape into that illusory world full of \"likes\". However, we are human beings, walking a path from cradle to grave, young on the way, aging on the way. We must connect with the real world instead of fearing things that haven\'t happened; we must have various relationships with real people instead of being like isolated islands that can only be viewed from a distance.</p><p>Those that don\'t kill us sometimes don\'t make us stronger, but just become a poetic or self-deprecating memory. While young, you can afford to lose, be open-minded, and experience. Those that don\'t kill us cannot become weapons in our hands in the chaotic and disorderly future, but they increase our resilience to resist fragility and sensitivity for our survival.</p>');
INSERT INTO `news` VALUES (2, '2025-02-16 18:50:33', 'College Should Seize Youth and Achieve Dreams with Sweat', 'College youth, the spring of life, the king of life, the flower of life, we should cherish this precious time. However, when we slowly climb on the wall covered with ivy in youth; when we still linger on the swaying tail of youth; when we try hard to grasp but can\'t, and pull hard only to scatter a一地的音符; should we look back and think? Fragmented memories occasionally flash across the lonely sky, floating in the boundless firmament, leaving only a few twinkling residual stars for us to ponder: youth is fleeting, like eastward flowing water—gone forever', 'Category Name 2', 'Publisher 2', 'upload/news_headportrait2.jpg', 2, '2025-02-16 18:50:33', 2, 2, 2, 'upload/news_picture2.jpg', '<p>  College youth, the spring of life, the king of life, the flower of life, we should cherish this precious time. However, when we slowly climb on the wall covered with ivy in youth; when we still linger on the swaying tail of youth; when we try hard to grasp but can\'t, and pull hard only to scatter a一地的音符; should we look back and think? Fragmented memories occasionally flash across the lonely sky, floating in the boundless firmament, leaving only a few twinkling residual stars for us to ponder: youth is fleeting, like eastward flowing water—gone forever.</p><p>  Time is ruthless, and youth is fleeting. Some people waste their youth, while others cherish it and make it bloom with brilliant light. As college students, we should be the latter. We should take advantage of the best years of our lives, study hard, broaden our horizons, and lay a solid foundation for our future.</p><p>  Learning is the primary task of college students. We should cherish the learning resources provided by the university, listen carefully to lectures, read extensively, and think deeply. We should not only master professional knowledge but also cultivate comprehensive qualities. We should learn to think independently, solve problems, and innovate. Only by continuously learning and improving ourselves can we keep up with the pace of the times and meet the challenges of the future.</p><p>  In addition to learning, we should also actively participate in social practice and campus activities. These activities can help us understand society, exercise our abilities, and make friends. We can join student clubs, participate in volunteer activities, or take part-time jobs. Through these experiences, we can accumulate social experience, improve our communication skills, and enhance our team spirit.</p><p>  Youth is a period of dreams and struggles. We should have lofty ideals and firm beliefs. We should dare to dream, dare to pursue, and dare to struggle. We should not be afraid of difficulties and setbacks, but face them bravely. We should believe that as long as we work hard, we can realize our dreams.</p><p>  College is a critical period for the formation of values and outlook on life. We should establish correct values, have a positive attitude towards life, and be grateful to the society. We should learn to care for others, help others, and contribute to the society. We should be good citizens who are responsible, ethical, and patriotic.</p><p>  Let us seize the day and live it to the fullest. Let us use our sweat to water the flowers of youth and achieve our dreams. Let us make our college life a wonderful chapter in our life journey.</p>');
INSERT INTO `news` VALUES (3, '2025-02-16 18:50:33', 'The Importance of Reading in the Digital Age', 'In the digital age, with the popularity of smartphones and the internet, people\'s reading habits have undergone significant changes. Many people prefer to read short articles, news, and social media posts on their phones rather than reading traditional books. However, reading traditional books still has irreplaceable value.', 'Category Name 3', 'Publisher 3', 'upload/news_headportrait3.jpg', 3, '2025-02-16 18:50:33', 3, 3, 3, 'upload/news_picture3.jpg', '<p>  In the digital age, with the popularity of smartphones and the internet, people\'s reading habits have undergone significant changes. Many people prefer to read short articles, news, and social media posts on their phones rather than reading traditional books. However, reading traditional books still has irreplaceable value.</p><p>  First of all, reading traditional books can help us concentrate. When we read a book, we need to focus on the content, which can train our attention and concentration. In contrast, when we read on our phones, we are often distracted by notifications, messages, and other apps. This can reduce our reading efficiency and comprehension.</p><p>  Secondly, reading traditional books can help us think deeply. Books usually have a complete structure and logical system, which can help us understand the content more thoroughly. We can take notes, underline important points, and reflect on the content while reading. This can help us develop critical thinking skills and improve our analytical abilities.</p><p>  Thirdly, reading traditional books can provide us with a richer reading experience. The texture of the paper, the smell of the ink, and the feeling of turning pages all contribute to a unique reading experience. This experience can make reading more enjoyable and memorable.</p><p>  Fourthly, reading traditional books can help us reduce stress. Reading can take us into a different world, away from the pressure and worries of daily life. It can help us relax and calm down. Studies have shown that reading can lower blood pressure, reduce stress hormones, and improve sleep quality.</p><p>  Finally, reading traditional books can help us build a personal library. We can collect books that we like, which can become a valuable asset. We can revisit these books anytime we want, and they can bring us new insights and inspiration every time we read them.</p><p>  In conclusion, although digital reading has its advantages, traditional reading still has irreplaceable value. We should encourage people to read more traditional books, especially in the digital age. Let us make reading a lifelong habit and enjoy the benefits it brings.</p>');
INSERT INTO `news` VALUES (4, '2025-02-16 18:50:33', 'The Role of Education in Personal Development', 'Education is one of the most important factors in personal development. It not only provides us with knowledge and skills but also shapes our values, attitudes, and behaviors. A good education can help us achieve our goals, realize our potential, and lead a fulfilling life.', 'Category Name 4', 'Publisher 4', 'upload/news_headportrait4.jpg', 4, '2025-02-16 18:50:33', 4, 4, 4, 'upload/news_picture4.jpg', '<p>  Education is one of the most important factors in personal development. It not only provides us with knowledge and skills but also shapes our values, attitudes, and behaviors. A good education can help us achieve our goals, realize our potential, and lead a fulfilling life.</p><p>  First of all, education provides us with knowledge and skills. It helps us understand the world around us, learn how to solve problems, and acquire the skills needed for our future careers. Without education, we would be limited in our ability to understand and interact with the world.</p><p>  Secondly, education shapes our values and attitudes. It teaches us what is right and wrong, what is important and what is not. It helps us develop a sense of responsibility, empathy, and respect for others. It also helps us form a positive outlook on life and a belief in our own abilities.</p><p>  Thirdly, education helps us develop critical thinking skills. It teaches us how to analyze information, evaluate arguments, and make informed decisions. These skills are essential for success in both personal and professional life.</p><p>  Fourthly, education expands our horizons. It exposes us to different cultures, ideas, and perspectives. This can help us become more open-minded, tolerant, and understanding of others.</p><p>  Finally, education provides us with opportunities. It can open doors to better jobs, higher incomes, and a better quality of life. It can also help us contribute more to society and make a positive difference in the world.</p><p>  In conclusion, education plays a crucial role in personal development. It is not just about acquiring knowledge and skills, but also about developing the whole person. We should value education and make the most of the educational opportunities available to us.</p>');
INSERT INTO `news` VALUES (5, '2025-02-16 18:50:33', 'The Benefits of Exercise for Physical and Mental Health', 'Exercise is not only good for our physical health but also for our mental health. Regular exercise can help us maintain a healthy weight, reduce the risk of chronic diseases, and improve our mood and mental well-being.', 'Category Name 5', 'Publisher 5', 'upload/news_headportrait5.jpg', 5, '2025-02-16 18:50:33', 5, 5, 5, 'upload/news_picture5.jpg', '<p>  Exercise is not only good for our physical health but also for our mental health. Regular exercise can help us maintain a healthy weight, reduce the risk of chronic diseases, and improve our mood and mental well-being.</p><p>  First of all, exercise is good for our physical health. It can help us maintain a healthy weight by burning calories. It can also strengthen our muscles and bones, improve our cardiovascular health, and reduce the risk of chronic diseases such as heart disease, diabetes, and cancer.</p><p>  Secondly, exercise is good for our mental health. It can release endorphins, which are natural mood lifters. It can reduce stress, anxiety, and depression. It can also improve our sleep quality and boost our self-esteem.</p><p>  Thirdly, exercise can improve our cognitive function. It can enhance our memory, attention, and problem-solving skills. It can also increase the production of brain-derived neurotrophic factor (BDNF), which is a protein that promotes the growth and survival of brain cells.</p><p>  Fourthly, exercise can help us build social connections. We can exercise with friends or join a sports team, which can help us meet new people and strengthen existing relationships.</p><p>  Finally, exercise can be fun. It can provide us with a sense of accomplishment and satisfaction. We can choose activities that we enjoy, such as walking, running, swimming, or playing sports.</p><p>  In conclusion, exercise is essential for both physical and mental health. We should make exercise a regular part of our lives. Even a small amount of exercise every day can make a big difference in our health and well-being.</p>');
INSERT INTO `news` VALUES (6, '2025-02-16 18:50:33', 'The Importance of Environmental Protection', 'Environmental protection is one of the most pressing issues facing the world today. With the rapid development of industry and the increase in population, the environment is facing unprecedented challenges. We need to take action to protect the environment for ourselves and future generations.', 'Category Name 6', 'Publisher 6', 'upload/news_headportrait6.jpg', 6, '2025-02-16 18:50:33', 6, 6, 6, 'upload/news_picture6.jpg', '<p>  Environmental protection is one of the most pressing issues facing the world today. With the rapid development of industry and the increase in population, the environment is facing unprecedented challenges. We need to take action to protect the environment for ourselves and future generations.</p><p>  First of all, environmental protection is important for our health. Air pollution, water pollution, and soil pollution can all have negative effects on our health. They can cause respiratory diseases, cardiovascular diseases, and other health problems.</p><p>  Secondly, environmental protection is important for the economy. A healthy environment is essential for sustainable economic development. It provides us with natural resources, such as clean water, clean air, and fertile soil. It also supports tourism and other industries that rely on a clean environment.</p><p>  Thirdly, environmental protection is important for biodiversity. The earth is home to millions of species of plants and animals. Environmental degradation can lead to the extinction of these species, which can disrupt ecosystems and have far-reaching consequences.</p><p>  Fourthly, environmental protection is important for future generations. We have a responsibility to leave a clean and healthy environment for our children and grandchildren. If we do not take action now, future generations will face even more severe environmental problems.</p><p>  Finally, environmental protection is a global issue. It requires the cooperation of all countries and all people. We need to work together to reduce pollution, conserve resources, and protect the environment.</p><p>  In conclusion, environmental protection is essential for our health, the economy, biodiversity, and future generations. We should all take action to protect the environment, no matter how small our contribution may be. Every little bit helps.</p>');
INSERT INTO `news` VALUES (7, '2025-02-16 18:50:33', 'The Value of Friendship', 'Friendship is one of the most important relationships in our lives. Good friends can support us, encourage us, and make our lives more meaningful. They can help us through difficult times and share our happiness.', 'Category Name 7', 'Publisher 7', 'upload/news_headportrait7.jpg', 7, '2025-02-16 18:50:33', 7, 7, 7, 'upload/news_picture7.jpg', '<p>  Friendship is one of the most important relationships in our lives. Good friends can support us, encourage us, and make our lives more meaningful. They can help us through difficult times and share our happiness.</p><p>  First of all, friends provide us with emotional support. They listen to our problems, offer advice, and comfort us when we are sad. They can help us cope with stress, anxiety, and depression.</p><p>  Secondly, friends encourage us to be our best selves. They challenge us to grow, learn, and improve. They celebrate our successes and help us learn from our failures.</p><p>  Thirdly, friends make our lives more enjoyable. They share our interests, participate in activities with us, and make us laugh. They can turn ordinary moments into memorable experiences.</p><p>  Fourthly, friends provide us with a sense of belonging. They make us feel accepted and valued. They create a support network that we can rely on.</p><p>  Finally, friends help us understand ourselves better. They reflect our strengths and weaknesses, and they provide us with honest feedback. This can help us grow and become better people.</p><p>  In conclusion, friendship is a valuable asset in our lives. We should cherish our friends and nurture our friendships. We should be good friends to others, just as we expect them to be good friends to us.</p>');
INSERT INTO `news` VALUES (8, '2025-02-16 18:50:33', 'The Power of Positive Thinking', 'Positive thinking is a powerful tool that can help us overcome challenges, achieve our goals, and lead a happy life. It can change our perspective, improve our mood, and increase our resilience.', 'Category Name 8', 'Publisher 8', 'upload/news_headportrait8.jpg', 8, '2025-02-16 18:50:33', 8, 8, 8, 'upload/news_picture8.jpg', '<p>  Positive thinking is a powerful tool that can help us overcome challenges, achieve our goals, and lead a happy life. It can change our perspective, improve our mood, and increase our resilience.</p><p>  First of all, positive thinking can help us overcome challenges. When we face difficulties, a positive attitude can help us see opportunities instead of obstacles. It can give us the courage and motivation to keep going.</p><p>  Secondly, positive thinking can help us achieve our goals. It can increase our self-confidence and belief in our abilities. It can help us stay focused and persistent, even when things get tough.</p><p>  Thirdly, positive thinking can improve our mood. It can reduce stress, anxiety, and depression. It can make us feel happier and more satisfied with our lives.</p><p>  Fourthly, positive thinking can improve our relationships. It can make us more approachable, friendly, and compassionate. It can help us build stronger and more meaningful relationships with others.</p><p>  Finally, positive thinking can improve our health. Studies have shown that positive thinking can boost our immune system, reduce the risk of chronic diseases, and increase our lifespan.</p><p>  In conclusion, positive thinking is a powerful tool that can have a profound impact on our lives. We should cultivate a positive attitude, focus on the good things in life, and learn to see the silver lining in every situation. With positive thinking, we can overcome any challenge and live a happy, fulfilling life.</p>');

-- ----------------------------
-- Table structure for news_category
-- ----------------------------
DROP TABLE IF EXISTS `news_category`;
CREATE TABLE `news_category`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT 'Primary Key',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT 'Creation Time',
  `category_name` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'Category Name',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 9 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci COMMENT = 'News Category' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of news_category
-- ----------------------------
INSERT INTO `news_category` VALUES (1, '2025-02-16 18:50:33', 'Category Name 1');
INSERT INTO `news_category` VALUES (2, '2025-02-16 18:50:33', 'Category Name 2');
INSERT INTO `news_category` VALUES (3, '2025-02-16 18:50:33', 'Category Name 3');
INSERT INTO `news_category` VALUES (4, '2025-02-16 18:50:33', 'Category Name 4');
INSERT INTO `news_category` VALUES (5, '2025-02-16 18:50:33', 'Category Name 5');
INSERT INTO `news_category` VALUES (6, '2025-02-16 18:50:33', 'Category Name 6');
INSERT INTO `news_category` VALUES (7, '2025-02-16 18:50:33', 'Category Name 7');
INSERT INTO `news_category` VALUES (8, '2025-02-16 18:50:33', 'Category Name 8');

-- ----------------------------
-- Table structure for repair_application
-- ----------------------------
DROP TABLE IF EXISTS `repair_application`;
CREATE TABLE `repair_application`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT 'Primary Key',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT 'Creation Time',
  `repair_order_no` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Repair Order No',
  `repair_name` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Repair Name',
  `repair_type` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Repair Type',
  `cover` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL COMMENT 'Cover',
  `repair_location` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Repair Location',
  `urgency_level` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Urgency Level',
  `application_time` datetime NULL DEFAULT NULL COMMENT 'Application Time',
  `fault_description` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL COMMENT 'Fault Description',
  `account` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Account',
  `name` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Name',
  `phone` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Phone',
  `approval_status` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Approval Status',
  `is_approved` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT 'Pending Approval' COMMENT 'Is Approved',
  `approval_reply` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL COMMENT 'Approval Reply',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `repair_order_no`(`repair_order_no` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 9 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci COMMENT = 'Repair Application' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of repair_application
-- ----------------------------
INSERT INTO `repair_application` VALUES (1, '2025-02-16 18:50:33', '1111111111', 'Repair Name 1', 'Repair Type 1', 'upload/repair_application_cover1.jpg,upload/repair_application_cover2.jpg,upload/repair_application_cover3.jpg', 'Repair Location 1', 'Urgency Level 1', '2025-02-16 18:50:33', 'Fault Description 1', 'Account 1', 'Name 1', '13823888881', 'Approved', 'Yes', '');
INSERT INTO `repair_application` VALUES (2, '2025-02-16 18:50:33', '2222222222', 'Repair Name 2', 'Repair Type 2', 'upload/repair_application_cover2.jpg,upload/repair_application_cover3.jpg,upload/repair_application_cover4.jpg', 'Repair Location 2', 'Urgency Level 2', '2025-02-16 18:50:33', 'Fault Description 2', 'Account 2', 'Name 2', '13823888882', 'Approved', 'Yes', '');
INSERT INTO `repair_application` VALUES (3, '2025-02-16 18:50:33', '3333333333', 'Repair Name 3', 'Repair Type 3', 'upload/repair_application_cover3.jpg,upload/repair_application_cover4.jpg,upload/repair_application_cover5.jpg', 'Repair Location 3', 'Urgency Level 3', '2025-02-16 18:50:33', 'Fault Description 3', 'Account 3', 'Name 3', '13823888883', 'Approved', 'Yes', '');
INSERT INTO `repair_application` VALUES (4, '2025-02-16 18:50:33', '4444444444', 'Repair Name 4', 'Repair Type 4', 'upload/repair_application_cover4.jpg,upload/repair_application_cover5.jpg,upload/repair_application_cover6.jpg', 'Repair Location 4', 'Urgency Level 4', '2025-02-16 18:50:33', 'Fault Description 4', 'Account 4', 'Name 4', '13823888884', 'Approved', 'Yes', '');
INSERT INTO `repair_application` VALUES (5, '2025-02-16 18:50:33', '5555555555', 'Repair Name 5', 'Repair Type 5', 'upload/repair_application_cover5.jpg,upload/repair_application_cover6.jpg,upload/repair_application_cover7.jpg', 'Repair Location 5', 'Urgency Level 5', '2025-02-16 18:50:33', 'Fault Description 5', 'Account 5', 'Name 5', '13823888885', 'Approved', 'Yes', '');
INSERT INTO `repair_application` VALUES (6, '2025-02-16 18:50:33', '6666666666', 'Repair Name 6', 'Repair Type 6', 'upload/repair_application_cover6.jpg,upload/repair_application_cover7.jpg,upload/repair_application_cover8.jpg', 'Repair Location 6', 'Urgency Level 6', '2025-02-16 18:50:33', 'Fault Description 6', 'Account 6', 'Name 6', '13823888886', 'Approved', 'Yes', '');
INSERT INTO `repair_application` VALUES (7, '2025-02-16 18:50:33', '7777777777', 'Repair Name 7', 'Repair Type 7', 'upload/repair_application_cover7.jpg,upload/repair_application_cover8.jpg,upload/repair_application_cover1.jpg', 'Repair Location 7', 'Urgency Level 7', '2025-02-16 18:50:33', 'Fault Description 7', 'Account 7', 'Name 7', '13823888887', 'Approved', 'Yes', '');
INSERT INTO `repair_application` VALUES (8, '2025-02-16 18:50:33', '8888888888', 'Repair Name 8', 'Repair Type 8', 'upload/repair_application_cover8.jpg,upload/repair_application_cover1.jpg,upload/repair_application_cover2.jpg', 'Repair Location 8', 'Urgency Level 8', '2025-02-16 18:50:33', 'Fault Description 8', 'Account 8', 'Name 8', '13823888888', 'Approved', 'Yes', '');

-- ----------------------------
-- Table structure for repair_approval
-- ----------------------------
DROP TABLE IF EXISTS `repair_approval`;
CREATE TABLE `repair_approval`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT 'Primary Key',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT 'Creation Time',
  `repair_order_no` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Repair Order No',
  `repair_name` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Repair Name',
  `repair_type` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Repair Type',
  `cover` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL COMMENT 'Cover',
  `repair_location` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Repair Location',
  `urgency_level` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Urgency Level',
  `application_time` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Application Time',
  `account` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Account',
  `name` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Name',
  `phone` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Phone',
  `reception_status` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Receive Status',
  `approval_time` datetime NULL DEFAULT NULL COMMENT 'Approval Time',
  `approval_result` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Approval Result',
  `approval_opinion` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL COMMENT 'Approval Opinion',
  `approver_username` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Approver Account',
  `approver_name` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Approver Name',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `repair_order_no`(`repair_order_no` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 9 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci COMMENT = 'Repair Approval' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of repair_approval
-- ----------------------------
INSERT INTO `repair_approval` VALUES (1, '2025-02-16 18:50:33', '1111111111', 'Repair Name 1', 'Repair Type 1', 'upload/repair_approval_cover1.jpg,upload/repair_approval_cover2.jpg,upload/repair_approval_cover3.jpg', 'Repair Location 1', 'Urgency Level 1', 'Application Time 1', 'Account 1', 'Name 1', '13823888881', 'Received', '2025-02-16 18:50:33', 'Approved', 'Approval Opinion 1', 'Approver Account 1', 'Approver Name 1');
INSERT INTO `repair_approval` VALUES (2, '2025-02-16 18:50:33', '2222222222', 'Repair Name 2', 'Repair Type 2', 'upload/repair_approval_cover2.jpg,upload/repair_approval_cover3.jpg,upload/repair_approval_cover4.jpg', 'Repair Location 2', 'Urgency Level 2', 'Application Time 2', 'Account 2', 'Name 2', '13823888882', 'Received', '2025-02-16 18:50:33', 'Approved', 'Approval Opinion 2', 'Approver Account 2', 'Approver Name 2');
INSERT INTO `repair_approval` VALUES (3, '2025-02-16 18:50:33', '3333333333', 'Repair Name 3', 'Repair Type 3', 'upload/repair_approval_cover3.jpg,upload/repair_approval_cover4.jpg,upload/repair_approval_cover5.jpg', 'Repair Location 3', 'Urgency Level 3', 'Application Time 3', 'Account 3', 'Name 3', '13823888883', 'Received', '2025-02-16 18:50:33', 'Approved', 'Approval Opinion 3', 'Approver Account 3', 'Approver Name 3');
INSERT INTO `repair_approval` VALUES (4, '2025-02-16 18:50:33', '4444444444', 'Repair Name 4', 'Repair Type 4', 'upload/repair_approval_cover4.jpg,upload/repair_approval_cover5.jpg,upload/repair_approval_cover6.jpg', 'Repair Location 4', 'Urgency Level 4', 'Application Time 4', 'Account 4', 'Name 4', '13823888884', 'Received', '2025-02-16 18:50:33', 'Approved', 'Approval Opinion 4', 'Approver Account 4', 'Approver Name 4');
INSERT INTO `repair_approval` VALUES (5, '2025-02-16 18:50:33', '5555555555', 'Repair Name 5', 'Repair Type 5', 'upload/repair_approval_cover5.jpg,upload/repair_approval_cover6.jpg,upload/repair_approval_cover7.jpg', 'Repair Location 5', 'Urgency Level 5', 'Application Time 5', 'Account 5', 'Name 5', '13823888885', 'Received', '2025-02-16 18:50:33', 'Approved', 'Approval Opinion 5', 'Approver Account 5', 'Approver Name 5');
INSERT INTO `repair_approval` VALUES (6, '2025-02-16 18:50:33', '6666666666', 'Repair Name 6', 'Repair Type 6', 'upload/repair_approval_cover6.jpg,upload/repair_approval_cover7.jpg,upload/repair_approval_cover8.jpg', 'Repair Location 6', 'Urgency Level 6', 'Application Time 6', 'Account 6', 'Name 6', '13823888886', 'Received', '2025-02-16 18:50:33', 'Approved', 'Approval Opinion 6', 'Approver Account 6', 'Approver Name 6');
INSERT INTO `repair_approval` VALUES (7, '2025-02-16 18:50:33', '7777777777', 'Repair Name 7', 'Repair Type 7', 'upload/repair_approval_cover7.jpg,upload/repair_approval_cover8.jpg,upload/repair_approval_cover1.jpg', 'Repair Location 7', 'Urgency Level 7', 'Application Time 7', 'Account 7', 'Name 7', '13823888887', 'Received', '2025-02-16 18:50:33', 'Approved', 'Approval Opinion 7', 'Approver Account 7', 'Approver Name 7');
INSERT INTO `repair_approval` VALUES (8, '2025-02-16 18:50:33', '8888888888', 'Repair Name 8', 'Repair Type 8', 'upload/repair_approval_cover8.jpg,upload/repair_approval_cover1.jpg,upload/repair_approval_cover2.jpg', 'Repair Location 8', 'Urgency Level 8', 'Application Time 8', 'Account 8', 'Name 8', '13823888888', 'Received', '2025-02-16 18:50:33', 'Approved', 'Approval Opinion 8', 'Approver Account 8', 'Approver Name 8');

-- ----------------------------
-- Table structure for repair_reception
-- ----------------------------
DROP TABLE IF EXISTS `repair_reception`;
CREATE TABLE `repair_reception`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT 'Primary Key',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT 'Creation Time',
  `repair_order_no` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Repair Order No',
  `repair_name` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Repair Name',
  `repair_type` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Repair Type',
  `cover` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL COMMENT 'Cover',
  `repair_location` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Repair Location',
  `application_time` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Application Time',
  `account` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Account',
  `name` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Name',
  `phone` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Phone',
  `reception_time` datetime NULL DEFAULT NULL COMMENT 'Reception Time',
  `repair_status` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Repair Status',
  `repair_username` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Repair Account',
  `repair_person_name` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Repair Person Name',
  `contact_method` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Contact Method',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 9 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci COMMENT = 'Repair Reception' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of repair_reception
-- ----------------------------
INSERT INTO `repair_reception` VALUES (1, '2025-02-16 18:50:33', 'Repair Order No 1', 'Repair Name 1', 'Repair Type 1', 'upload/repair_reception_cover1.jpg,upload/repair_reception_cover2.jpg,upload/repair_reception_cover3.jpg', 'Repair Location 1', 'Application Time 1', 'Account 1', 'Name 1', '13823888881', '2025-02-16 18:50:33', 'Completed', 'Repair Account 1', 'Repair Person Name 1', '13823888881');
INSERT INTO `repair_reception` VALUES (2, '2025-02-16 18:50:33', 'Repair Order No 2', 'Repair Name 2', 'Repair Type 2', 'upload/repair_reception_cover2.jpg,upload/repair_reception_cover3.jpg,upload/repair_reception_cover4.jpg', 'Repair Location 2', 'Application Time 2', 'Account 2', 'Name 2', '13823888882', '2025-02-16 18:50:33', 'Completed', 'Repair Account 2', 'Repair Person Name 2', '13823888882');
INSERT INTO `repair_reception` VALUES (3, '2025-02-16 18:50:33', 'Repair Order No 3', 'Repair Name 3', 'Repair Type 3', 'upload/repair_reception_cover3.jpg,upload/repair_reception_cover4.jpg,upload/repair_reception_cover5.jpg', 'Repair Location 3', 'Application Time 3', 'Account 3', 'Name 3', '13823888883', '2025-02-16 18:50:33', 'Completed', 'Repair Account 3', 'Repair Person Name 3', '13823888883');
INSERT INTO `repair_reception` VALUES (4, '2025-02-16 18:50:33', 'Repair Order No 4', 'Repair Name 4', 'Repair Type 4', 'upload/repair_reception_cover4.jpg,upload/repair_reception_cover5.jpg,upload/repair_reception_cover6.jpg', 'Repair Location 4', 'Application Time 4', 'Account 4', 'Name 4', '13823888884', '2025-02-16 18:50:33', 'Completed', 'Repair Account 4', 'Repair Person Name 4', '13823888884');
INSERT INTO `repair_reception` VALUES (5, '2025-02-16 18:50:33', 'Repair Order No 5', 'Repair Name 5', 'Repair Type 5', 'upload/repair_reception_cover5.jpg,upload/repair_reception_cover6.jpg,upload/repair_reception_cover7.jpg', 'Repair Location 5', 'Application Time 5', 'Account 5', 'Name 5', '13823888885', '2025-02-16 18:50:33', 'Completed', 'Repair Account 5', 'Repair Person Name 5', '13823888885');
INSERT INTO `repair_reception` VALUES (6, '2025-02-16 18:50:33', 'Repair Order No 6', 'Repair Name 6', 'Repair Type 6', 'upload/repair_reception_cover6.jpg,upload/repair_reception_cover7.jpg,upload/repair_reception_cover8.jpg', 'Repair Location 6', 'Application Time 6', 'Account 6', 'Name 6', '13823888886', '2025-02-16 18:50:33', 'Completed', 'Repair Account 6', 'Repair Person Name 6', '13823888886');
INSERT INTO `repair_reception` VALUES (7, '2025-02-16 18:50:33', 'Repair Order No 7', 'Repair Name 7', 'Repair Type 7', 'upload/repair_reception_cover7.jpg,upload/repair_reception_cover8.jpg,upload/repair_reception_cover1.jpg', 'Repair Location 7', 'Application Time 7', 'Account 7', 'Name 7', '13823888887', '2025-02-16 18:50:33', 'Completed', 'Repair Account 7', 'Repair Person Name 7', '13823888887');
INSERT INTO `repair_reception` VALUES (8, '2025-02-16 18:50:33', 'Repair Order No 8', 'Repair Name 8', 'Repair Type 8', 'upload/repair_reception_cover8.jpg,upload/repair_reception_cover1.jpg,upload/repair_reception_cover2.jpg', 'Repair Location 8', 'Application Time 8', 'Account 8', 'Name 8', '13823888888', '2025-02-16 18:50:33', 'Completed', 'Repair Account 8', 'Repair Person Name 8', '13823888888');

-- ----------------------------
-- Table structure for repair_result
-- ----------------------------
DROP TABLE IF EXISTS `repair_result`;
CREATE TABLE `repair_result`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT 'Primary Key',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT 'Creation Time',
  `repair_order_no` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Repair Order No',
  `repair_name` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Repair Name',
  `repair_type` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Repair Type',
  `cover` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL COMMENT 'Cover',
  `repair_location` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Repair Location',
  `application_time` datetime NULL DEFAULT NULL COMMENT 'Application Time',
  `account` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Account',
  `name` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Name',
  `phone` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Phone',
  `completion_time` datetime NULL DEFAULT NULL COMMENT 'Completion Time',
  `repair_duration` int NULL DEFAULT NULL COMMENT 'Repair Duration',
  `repair_username` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Repair Account',
  `repair_person_name` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Repair Person Name',
  `contact_method` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Contact Method',
  `repair_result` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL COMMENT 'Repair Result',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 9 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci COMMENT = 'Repair Result' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of repair_result
-- ----------------------------
INSERT INTO `repair_result` VALUES (1, '2025-02-16 18:50:33', 'Repair Order No 1', 'Repair Name 1', 'Repair Type 1', 'upload/repair_result_cover1.jpg,upload/repair_result_cover2.jpg,upload/repair_result_cover3.jpg', 'Repair Location 1', '2025-02-16 18:50:33', 'Account 1', 'Name 1', '13823888881', '2025-02-16 18:50:33', 1, 'Repair Account 1', 'Repair Person Name 1', '13823888881', 'Repair Result 1');
INSERT INTO `repair_result` VALUES (2, '2025-02-16 18:50:33', 'Repair Order No 2', 'Repair Name 2', 'Repair Type 2', 'upload/repair_result_cover2.jpg,upload/repair_result_cover3.jpg,upload/repair_result_cover4.jpg', 'Repair Location 2', '2025-02-16 18:50:33', 'Account 2', 'Name 2', '13823888882', '2025-02-16 18:50:33', 2, 'Repair Account 2', 'Repair Person Name 2', '13823888882', 'Repair Result 2');
INSERT INTO `repair_result` VALUES (3, '2025-02-16 18:50:33', 'Repair Order No 3', 'Repair Name 3', 'Repair Type 3', 'upload/repair_result_cover3.jpg,upload/repair_result_cover4.jpg,upload/repair_result_cover5.jpg', 'Repair Location 3', '2025-02-16 18:50:33', 'Account 3', 'Name 3', '13823888883', '2025-02-16 18:50:33', 3, 'Repair Account 3', 'Repair Person Name 3', '13823888883', 'Repair Result 3');
INSERT INTO `repair_result` VALUES (4, '2025-02-16 18:50:33', 'Repair Order No 4', 'Repair Name 4', 'Repair Type 4', 'upload/repair_result_cover4.jpg,upload/repair_result_cover5.jpg,upload/repair_result_cover6.jpg', 'Repair Location 4', '2025-02-16 18:50:33', 'Account 4', 'Name 4', '13823888884', '2025-02-16 18:50:33', 4, 'Repair Account 4', 'Repair Person Name 4', '13823888884', 'Repair Result 4');
INSERT INTO `repair_result` VALUES (5, '2025-02-16 18:50:33', 'Repair Order No 5', 'Repair Name 5', 'Repair Type 5', 'upload/repair_result_cover5.jpg,upload/repair_result_cover6.jpg,upload/repair_result_cover7.jpg', 'Repair Location 5', '2025-02-16 18:50:33', 'Account 5', 'Name 5', '13823888885', '2025-02-16 18:50:33', 5, 'Repair Account 5', 'Repair Person Name 5', '13823888885', 'Repair Result 5');
INSERT INTO `repair_result` VALUES (6, '2025-02-16 18:50:33', 'Repair Order No 6', 'Repair Name 6', 'Repair Type 6', 'upload/repair_result_cover6.jpg,upload/repair_result_cover7.jpg,upload/repair_result_cover8.jpg', 'Repair Location 6', '2025-02-16 18:50:33', 'Account 6', 'Name 6', '13823888886', '2025-02-16 18:50:33', 6, 'Repair Account 6', 'Repair Person Name 6', '13823888886', 'Repair Result 6');
INSERT INTO `repair_result` VALUES (7, '2025-02-16 18:50:33', 'Repair Order No 7', 'Repair Name 7', 'Repair Type 7', 'upload/repair_result_cover7.jpg,upload/repair_result_cover8.jpg,upload/repair_result_cover1.jpg', 'Repair Location 7', '2025-02-16 18:50:33', 'Account 7', 'Name 7', '13823888887', '2025-02-16 18:50:33', 7, 'Repair Account 7', 'Repair Person Name 7', '13823888887', 'Repair Result 7');
INSERT INTO `repair_result` VALUES (8, '2025-02-16 18:50:33', 'Repair Order No 8', 'Repair Name 8', 'Repair Type 8', 'upload/repair_result_cover8.jpg,upload/repair_result_cover1.jpg,upload/repair_result_cover2.jpg', 'Repair Location 8', '2025-02-16 18:50:33', 'Account 8', 'Name 8', '13823888888', '2025-02-16 18:50:33', 8, 'Repair Account 8', 'Repair Person Name 8', '13823888888', 'Repair Result 8');

-- ----------------------------
-- Table structure for repair_staff
-- ----------------------------
DROP TABLE IF EXISTS `repair_staff`;
CREATE TABLE `repair_staff`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT 'Primary Key',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT 'Creation Time',
  `repair_username` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'Repair Account',
  `password` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'Password',
  `repair_name` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'Repair Name',
  `gender` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Gender',
  `contact_method` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Contact Method',
  `avatar` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL COMMENT 'Avatar',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `repair_username`(`repair_username` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 1772669511104 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci COMMENT = 'Repair Staff' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of repair_staff
-- ----------------------------
INSERT INTO `repair_staff` VALUES (21, '2025-02-16 18:50:33', 'Repair Account 1', '123456', 'Repair Person Name 1', 'Male', '13823888881', 'upload/repair_staff_avatar1.jpg');
INSERT INTO `repair_staff` VALUES (22, '2025-02-16 18:50:33', 'Repair Account 2', '123456', 'Repair Person Name 2', 'Male', '13823888882', 'upload/repair_staff_avatar2.jpg');
INSERT INTO `repair_staff` VALUES (23, '2025-02-16 18:50:33', 'Repair Account 3', '123456', 'Repair Person Name 3', 'Male', '13823888883', 'upload/repair_staff_avatar3.jpg');
INSERT INTO `repair_staff` VALUES (24, '2025-02-16 18:50:33', 'Repair Account 4', '123456', 'Repair Person Name 4', 'Male', '13823888884', 'upload/repair_staff_avatar4.jpg');
INSERT INTO `repair_staff` VALUES (25, '2025-02-16 18:50:33', 'Repair Account 5', '123456', 'Repair Person Name 5', 'Male', '13823888885', 'upload/repair_staff_avatar5.jpg');
INSERT INTO `repair_staff` VALUES (26, '2025-02-16 18:50:33', 'Repair Account 6', '123456', 'Repair Person Name 6', 'Male', '13823888886', 'upload/repair_staff_avatar6.jpg');
INSERT INTO `repair_staff` VALUES (28, '2025-02-16 18:50:33', 'Repair Account 8', '123456', 'Repair Person Name 8', 'Male', '13823888888', 'upload/1772695807099.jpeg');
INSERT INTO `repair_staff` VALUES (1772669511103, '2026-03-05 08:11:51', '111111', '123456', 'xjsjdjdjd', 'Male', '', 'upload/1772669496582.jpeg');

-- ----------------------------
-- Table structure for repair_type
-- ----------------------------
DROP TABLE IF EXISTS `repair_type`;
CREATE TABLE `repair_type`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT 'Primary Key',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT 'Creation Time',
  `repair_type` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Repair Type',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `repair_type`(`repair_type` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 9 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci COMMENT = 'Repair Type' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of repair_type
-- ----------------------------
INSERT INTO `repair_type` VALUES (1, '2025-02-16 18:50:33', 'Repair Type 1');
INSERT INTO `repair_type` VALUES (2, '2025-02-16 18:50:33', 'Repair Type 2');
INSERT INTO `repair_type` VALUES (3, '2025-02-16 18:50:33', 'Repair Type 3');
INSERT INTO `repair_type` VALUES (4, '2025-02-16 18:50:33', 'Repair Type 4');
INSERT INTO `repair_type` VALUES (5, '2025-02-16 18:50:33', 'Repair Type 5');
INSERT INTO `repair_type` VALUES (6, '2025-02-16 18:50:33', 'Repair Type 6');
INSERT INTO `repair_type` VALUES (7, '2025-02-16 18:50:33', 'Repair Type 7');
INSERT INTO `repair_type` VALUES (8, '2025-02-16 18:50:33', 'Repair Type 8');

-- ----------------------------
-- Table structure for storeup
-- ----------------------------
DROP TABLE IF EXISTS `storeup`;
CREATE TABLE `storeup`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT 'Primary Key',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT 'Creation Time',
  `userid` bigint NOT NULL COMMENT 'User ID',
  `refid` bigint NULL DEFAULT NULL COMMENT 'Product ID',
  `tablename` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Table Name',
  `name` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'Name',
  `picture` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL COMMENT 'Picture',
  `type` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT '1' COMMENT 'Type',
  `inteltype` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Recommendation Type',
  `remark` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Remark',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci COMMENT = 'Collection' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of storeup
-- ----------------------------

-- ----------------------------
-- Table structure for syslog
-- ----------------------------
DROP TABLE IF EXISTS `syslog`;
CREATE TABLE `syslog`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT 'Primary Key',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT 'Creation Time',
  `username` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'Username',
  `operation` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'User Operation',
  `method` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Request Method',
  `params` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL COMMENT 'Request Parameters',
  `time` bigint NULL DEFAULT NULL COMMENT 'Request Duration (milliseconds)',
  `ip` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'IP Address',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 1 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci COMMENT = 'System Log' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of syslog
-- ----------------------------

-- ----------------------------
-- Table structure for user
-- ----------------------------
DROP TABLE IF EXISTS `user`;
CREATE TABLE `user`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT 'Primary Key',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT 'Creation Time',
  `account` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'Account',
  `name` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'Name',
  `password` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL COMMENT 'Password',
  `gender` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Gender',
  `phone` varchar(200) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL DEFAULT NULL COMMENT 'Phone',
  `avatar` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NULL COMMENT 'Avatar',
  PRIMARY KEY (`id`) USING BTREE,
  UNIQUE INDEX `account`(`account` ASC) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 19 CHARACTER SET = utf8mb4 COLLATE = utf8mb4_unicode_ci COMMENT = 'User' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of user
-- ----------------------------
INSERT INTO `user` VALUES (11, '2025-02-16 18:50:33', 'Account 1', 'Name 1', '123456', 'Male', '13823888881', 'upload/user_avatar1.jpg');
INSERT INTO `user` VALUES (12, '2025-02-16 18:50:33', 'Account 2', 'Name 2', '123456', 'Male', '13823888882', 'upload/user_avatar2.jpg');
INSERT INTO `user` VALUES (13, '2025-02-16 18:50:33', 'Account 3', 'Name 3', '123456', 'Male', '13823888883', 'upload/user_avatar3.jpg');
INSERT INTO `user` VALUES (14, '2025-02-16 18:50:33', 'Account 4', 'Name 4', '123456', 'Male', '13823888884', 'upload/user_avatar4.jpg');
INSERT INTO `user` VALUES (15, '2025-02-16 18:50:33', 'Account 5', 'Name 5', '123456', 'Male', '13823888885', 'upload/user_avatar5.jpg');
INSERT INTO `user` VALUES (16, '2025-02-16 18:50:33', 'Account 6', 'Name 6', '123456', 'Male', '13823888886', 'upload/user_avatar6.jpg');
INSERT INTO `user` VALUES (17, '2025-02-16 18:50:33', 'Account 7', 'Name 7', '123456', 'Male', '13823888887', 'upload/user_avatar7.jpg');
INSERT INTO `user` VALUES (18, '2025-02-16 18:50:33', 'Account 8', 'Name 8', '123456', 'Male', '13823888888', 'upload/1772695831464.jpeg');

-- ----------------------------
-- Table structure for users
-- ----------------------------
DROP TABLE IF EXISTS `users`;
CREATE TABLE `users`  (
  `id` bigint NOT NULL AUTO_INCREMENT COMMENT 'Primary Key',
  `username` varchar(100) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT 'Username',
  `password` varchar(100) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL COMMENT 'Password',
  `image` varchar(200) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT NULL COMMENT 'Avatar',
  `role` varchar(100) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NULL DEFAULT 'Admin' COMMENT 'Role',
  `addtime` timestamp NOT NULL DEFAULT CURRENT_TIMESTAMP COMMENT 'Creation Time',
  PRIMARY KEY (`id`) USING BTREE
) ENGINE = InnoDB AUTO_INCREMENT = 2 CHARACTER SET = utf8mb3 COLLATE = utf8mb3_general_ci COMMENT = 'Admin' ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of users
-- ----------------------------
INSERT INTO `users` VALUES (1, 'admin', '123456', 'upload/image1.jpg', 'Admin', '2025-02-16 18:50:33');

SET FOREIGN_KEY_CHECKS = 1;
