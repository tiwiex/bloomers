import frappe

def populate_stories():
    """
    Populate the Bloomers Story DocType with pre-defined stories.
    """
    stories = [
        {
            "title": "The Friendly Forest",
            "keywords": "animals, forest, friendship, teamwork",
            "content": """
            <h1>The Friendly Forest</h1>
            
            <p>Once upon a time, in a lush green forest, there lived many animals who were the best of friends. There was Oliver the Owl, who was very wise and helped all the animals with their problems. Sammy the Squirrel, who was always collecting nuts and sharing them with everyone. And Bella the Bunny, who could hop faster than anyone else.</p>
            
            <p>One day, a big storm came to the forest. The wind blew strongly, and the rain poured heavily. All the animals were scared and didn't know what to do.</p>
            
            <p>Oliver the Owl called everyone to gather in the big hollow tree. "Don't worry, friends," he said. "If we stay together and help each other, we'll be safe."</p>
            
            <p>Sammy the Squirrel shared his collection of nuts with everyone so they wouldn't be hungry. Bella the Bunny hopped around, making sure everyone was comfortable.</p>
            
            <p>The storm lasted all night, but the animals weren't scared anymore because they were together. When morning came, the storm had passed, and the sun was shining brightly.</p>
            
            <p>The animals came out of the hollow tree and saw that some parts of the forest were damaged. Without being asked, they all started working together to fix their homes and help each other.</p>
            
            <p>From that day on, the animals of the friendly forest knew that no matter what problem they faced, they could overcome it by working together and being kind to one another.</p>
            
            <p>And that's the story of the friendly forest, where friendship and kindness made every day special.</p>
            """,
            "age_group": "All",
            "is_active": 1
        },
        {
            "title": "The Little Star's Big Adventure",
            "keywords": "space, stars, astronomy, confidence",
            "content": """
            <h1>The Little Star's Big Adventure</h1>
            
            <p>High up in the night sky, there was a little star named Twinkle. Twinkle was smaller than all the other stars and didn't shine as brightly. Sometimes, Twinkle felt sad about being so small.</p>
            
            <p>One night, the Moon noticed Twinkle looking sad. "Why are you sad, little star?" asked the Moon.</p>
            
            <p>"I'm so small, and I don't shine very brightly. No one ever notices me," replied Twinkle.</p>
            
            <p>The Moon smiled kindly and said, "Size doesn't matter, Twinkle. What matters is how you make others feel. Your light may be small, but it's special in its own way."</p>
            
            <p>Twinkle wasn't sure what the Moon meant, but decided to try to be happier. The next night, Twinkle noticed a small spaceship flying nearby. Inside was a young astronaut who seemed to be lost.</p>
            
            <p>The astronaut's navigation system had broken, and they couldn't find their way back to Earth. They looked out the window, feeling scared and alone.</p>
            
            <p>Twinkle decided to help. Even though Twinkle's light was small, the little star began to twinkle extra brightly, blinking in a special pattern.</p>
            
            <p>The astronaut noticed Twinkle's blinking light and remembered something they had learned: Earth was located near a small star that had a unique twinkling pattern. Following Twinkle's light, the astronaut was able to find their way back to Earth safely.</p>
            
            <p>Later, the astronaut told everyone about the special little star that had guided them home. People all over the world began to look for Twinkle in the night sky.</p>
            
            <p>Twinkle was no longer sad about being small. The little star had learned that even the smallest light can make a big difference when it shines at the right time for someone who needs it.</p>
            
            <p>And so, Twinkle continued to shine happily in the night sky, knowing that being yourself is what makes you special.</p>
            """,
            "age_group": "All",
            "is_active": 1
        },
        {
            "title": "The Ocean's Secret",
            "keywords": "ocean, sea, marine life, environment, conservation",
            "content": """
            <h1>The Ocean's Secret</h1>
            
            <p>Deep beneath the blue waves of the ocean lived a colorful fish named Rainbow. Rainbow had scales of every color: red, orange, yellow, green, blue, and purple. All the other sea creatures admired Rainbow's beautiful colors.</p>
            
            <p>One day, Rainbow discovered a dark cave that no one had ever explored before. Being curious, Rainbow decided to swim inside to see what was there.</p>
            
            <p>Inside the cave, Rainbow found an old, wise turtle named Wisdom. Wisdom's shell was faded and cracked, and he looked very sad.</p>
            
            <p>"Why are you so sad?" asked Rainbow.</p>
            
            <p>Wisdom sighed, "The ocean is becoming polluted. Many sea creatures are getting sick, and plants are dying. I've been trying to clean this area, but I'm too old and slow to do it alone."</p>
            
            <p>Rainbow felt sorry for Wisdom and wanted to help. "I'll help you clean the cave," offered Rainbow.</p>
            
            <p>"Thank you, but this problem is too big for just the two of us," replied Wisdom.</p>
            
            <p>Rainbow thought for a moment and had an idea. "I'll ask my friends to help too!"</p>
            
            <p>Rainbow swam out of the cave and told all the sea creatures about the pollution problem. At first, they were hesitant to help, but Rainbow's enthusiasm convinced them.</p>
            
            <p>Together, the sea creatures worked hard to clean the ocean. They picked up trash, cleared away harmful substances, and planted new coral reefs. It was hard work, but they didn't give up.</p>
            
            <p>After many days of working together, the ocean began to look clean and healthy again. The water became clearer, plants started growing better, and sick creatures began to recover.</p>
            
            <p>Wisdom was amazed by what they had accomplished. "You've shown that when we work together, we can solve even the biggest problems," he said to Rainbow.</p>
            
            <p>From that day on, all the sea creatures promised to take care of their ocean home and to teach others about the importance of keeping the ocean clean.</p>
            
            <p>And so, the ocean's secret was revealed: the power of working together can make a big difference in protecting our beautiful world.</p>
            """,
            "age_group": "All",
            "is_active": 1
        },
        {
            "title": "The Kind Dinosaur",
            "keywords": "dinosaurs, kindness, prehistoric, friendship",
            "content": """
            <h1>The Kind Dinosaur</h1>
            
            <p>Millions of years ago, when dinosaurs roamed the Earth, there lived a young Brachiosaurus named Benny. Benny was very tall with a long neck that could reach the highest leaves on the trees.</p>
            
            <p>Benny was different from the other dinosaurs in his herd. While they would keep all the tasty leaves for themselves, Benny would share the leaves he could reach with smaller dinosaurs who couldn't reach them.</p>
            
            <p>One day, a terrible drought came to the land. The rivers dried up, and many of the plants began to die. All the dinosaurs were hungry and thirsty.</p>
            
            <p>Benny remembered that beyond the mountains, there was a valley with a lake and plenty of green trees. He told the other dinosaurs about it, but they were too weak to make the long journey.</p>
            
            <p>"I'll go and bring back food and water," Benny offered.</p>
            
            <p>The journey was long and difficult. Benny had to cross hot, dry plains and climb steep mountains. But he kept going, thinking of all the hungry dinosaurs waiting for him.</p>
            
            <p>When Benny finally reached the valley, he found it just as he remembered – full of fresh water and green leaves. He drank from the lake and then gathered as many leaves as he could carry in his mouth.</p>
            
            <p>On his way back, Benny met other dinosaurs who were also suffering from the drought. Even though he was tired and the leaves were for his herd, Benny shared some with each dinosaur he met.</p>
            
            <p>By the time Benny returned to his herd, he had very few leaves left. But he had something more important – he had made friends with many different types of dinosaurs, and they all followed him back to the valley.</p>
            
            <p>Together, the dinosaurs made a new home in the green valley. They learned from Benny's example and began to share and help each other. Even the meat-eating dinosaurs promised not to hunt the plant-eaters who were now their friends.</p>
            
            <p>Benny's kindness had not only saved his herd but had created a peaceful place where all dinosaurs could live together.</p>
            
            <p>And so, the kind dinosaur taught everyone that sharing and helping others is the best way to live, no matter how big or small you are.</p>
            """,
            "age_group": "All",
            "is_active": 1
        },
        {
            "title": "The Rainbow Friends",
            "keywords": "friendship, diversity, teamwork, colors",
            "content": """
            <h1>The Rainbow Friends</h1>
            
            <p>In the colorful town of Spectrum, there lived seven friends who were known as the Rainbow Friends because each one loved a different color of the rainbow.</p>
            
            <p>Ruby loved red and was very energetic. She was the fastest runner in town and organized all the sports events.</p>
            
            <p>Olive loved orange and was very creative. She could make beautiful art out of anything she found.</p>
            
            <p>Yara loved yellow and was always cheerful. Her smile could brighten anyone's day.</p>
            
            <p>Greta loved green and cared deeply about nature. She planted trees and flowers all around town.</p>
            
            <p>Bella loved blue and was very thoughtful. She wrote stories and poems that touched everyone's hearts.</p>
            
            <p>Indigo loved indigo and was very wise. She knew the history of the town and gave good advice to anyone who asked.</p>
            
            <p>Violet loved purple and was very musical. She could play any instrument and taught music to the town's children.</p>
            
            <p>One day, the mayor announced a contest: whoever came up with the best idea to improve the town would win a prize – a new playground for the children.</p>
            
            <p>The Rainbow Friends all wanted to win the contest, but each had a different idea.</p>
            
            <p>Ruby wanted to create more sports fields. Olive wanted to start an art program. Yara suggested a community picnic. Greta wanted to plant a community garden. Bella proposed a book exchange program. Indigo thought of a program where elders could teach skills to young people. And Violet wanted to paint a big mural in the town square.</p>
            
            <p>At first, they each worked on their own ideas. But soon they realized they were competing against each other instead of working together.</p>
            
            <p>"This doesn't feel right," said Ruby. "We're friends, not competitors."</p>
            
            <p>"Me too," said Violet, and all the others nodded in agreement.</p>
            
            <p>"Maybe instead of choosing just one idea, we could combine all our ideas into one big project," suggested Bella.</p>
            
            <p>The Rainbow Friends got excited and started planning. They decided to create a Rainbow Day for the town. They would have sports activities (Ruby's idea), art stations (Olive's idea), a community picnic (Yara's idea), plant trees and flowers (Greta's idea), a book exchange (Bella's idea), paint a community mural (Violet's idea), and invite the town's elders to share stories and skills (Indigo's idea).</p>
            
            <p>The Rainbow Friends worked hard together, using each person's talents and ideas. When Rainbow Day came, the whole town participated and had a wonderful time. The Rainbow Friends won the contest, and the new playground was built.</p>
            
            <p>But the best prize was learning that when friends respect each other's differences and work together, combining all their unique talents and ideas, they can create something more beautiful and amazing than any one person could do alone – just like how different colors come together to make a rainbow.</p>
            """,
            "age_group": "All",
            "is_active": 1
        },
        {
            "title": "The First Day of School",
            "keywords": "school, education, friendship, courage",
            "content": """
            <h1>The First Day of School</h1>
            
            <p>Max couldn't sleep. Tomorrow was his first day at a new school, and his tummy felt like it was full of butterflies. He was going to be in second grade, but he didn't know anyone at Oakwood Elementary.</p>
            
            <p>"What if no one likes me?" Max whispered to his stuffed bear, Buddy. "What if I can't find my classroom? What if the work is too hard?"</p>
            
            <p>In the morning, Max's mom helped him get ready. She packed his favorite lunch – a peanut butter and banana sandwich, apple slices, and a chocolate chip cookie. She also slipped a little note inside that said, "You're going to do great today! Love, Mom."</p>
            
            <p>When they arrived at school, Max held his mom's hand tightly. The school seemed so big, and there were so many kids running around.</p>
            
            <p>Ms. Chen, Max's new teacher, greeted them at the classroom door with a warm smile. "You must be Max! We're so happy to have you join our class."</p>
            
            <p>Max said goodbye to his mom and nervously entered the classroom. Ms. Chen showed him to his desk, which had his name on it and a welcome card made by the class.</p>
            
            <p>"Class, this is Max, our new friend," announced Ms. Chen. "Let's all make him feel welcome."</p>
            
            <p>A girl named Lily, who sat next to Max, smiled at him. "I was new last year," she whispered. "Don't worry, everyone is really nice here."</p>
            
            <p>During morning circle time, Ms. Chen asked everyone to share one interesting fact about themselves. When it was Max's turn, he shyly said, "I can do a really good dinosaur roar."</p>
            
            <p>"Can we hear it?" asked Ms. Chen.</p>
            
            <p>Max took a deep breath and let out his best dinosaur roar. The whole class clapped and cheered.</p>
            
            <p>"That was awesome!" said a boy named Carlos. "I love dinosaurs too!"</p>
            
            <p>At recess, Carlos invited Max to play dinosaur explorers with him and some other kids. At lunch, Lily asked Max to sit with her and her friends. By the end of the day, Max had learned everyone's names and had even been invited to Carlos's birthday party on the weekend.</p>
            
            <p>When his mom picked him up, Max couldn't stop talking about his day – about Ms. Chen's cool science demonstration, about playing dinosaur explorers at recess, about his new friends Lily and Carlos.</p>
            
            <p>That night, as Max got ready for bed, he told Buddy, "School isn't scary after all. It's actually pretty fun. I can't wait to go back tomorrow!"</p>
            
            <p>And for the first time in days, Max fell asleep right away, dreaming of all the adventures he would have with his new friends at Oakwood Elementary.</p>
            """,
            "age_group": "Early Elementary (6-8)",
            "is_active": 1
        },
        {
            "title": "The Four Season Friends",
            "keywords": "seasons, nature, weather, friendship, cycle",
            "content": """
            <h1>The Four Season Friends</h1>
            
            <p>In a magical meadow lived four very special friends: Sunny Summer, Autumn Leaf, Winter Snowflake, and Spring Blossom. Each friend was in charge of bringing their season to the meadow.</p>
            
            <p>Sunny Summer had golden hair that shone like the sun. When it was her turn to bring summer, she would dance around the meadow, making the days warm and long. The flowers would bloom brightly, the trees would grow full and green, and all the animals would play in the warm sunshine.</p>
            
            <p>Autumn Leaf had hair the color of fall leaves – red, orange, and gold. When it was his turn to bring autumn, he would gently blow across the meadow, turning the leaves into beautiful colors. The days would grow shorter, the air would become crisp, and animals would begin gathering food for the winter.</p>
            
            <p>Winter Snowflake had silvery white hair that sparkled like frost. When it was her turn to bring winter, she would wrap the meadow in a blanket of snow. The days would be short, the nights long, and everything would be quiet and peaceful as the meadow rested under its snowy blanket.</p>
            
            <p>Spring Blossom had hair the color of new leaves and was crowned with tiny flowers. When it was his turn to bring spring, he would whisper to all the sleeping plants, waking them up. New leaves would appear on the trees, flowers would start to bloom, and baby animals would be born.</p>
            
            <p>The four friends loved bringing their seasons to the meadow, but they had one problem – they never got to spend time together because each one came at a different time of year.</p>
            
            <p>One day, they decided to meet at the center of the meadow, right where the seasons changed. It was a magical spot where they could all exist together for just one day.</p>
            
            <p>When they met, they shared stories about their seasons. Sunny Summer talked about the joy of long, warm days and children playing. Autumn Leaf described the beauty of colorful leaves and the fun of jumping into leaf piles. Winter Snowflake told tales of snowball fights and the peacefulness of a world covered in white. Spring Blossom shared the excitement of new beginnings and the happiness of the first flower blooms.</p>
            
            <p>As they talked, they realized something important – each season was special in its own way, and the meadow needed all four seasons to be healthy and beautiful. The warm summer helped plants grow strong, the fall allowed trees to rest and drop seeds, the winter gave the ground time to sleep and recover, and the spring brought new life and beginnings.</p>
            
            <p>From that day on, whenever the seasons changed, the four friends would leave little gifts for each other at their special meeting spot. Sunny Summer would leave seashells for Autumn Leaf. Autumn Leaf would leave colorful leaves for Winter Snowflake. Winter Snowflake would leave ice crystals for Spring Blossom. And Spring Blossom would leave flower seeds for Sunny Summer.</p>
            
            <p>And so, the cycle continued, with each season bringing its own special magic to the meadow, and the four friends forever connected in their important work of keeping the balance of nature.</p>
            """,
            "age_group": "All",
            "is_active": 1
        },
        {
            "title": "The Magic Paintbrush",
            "keywords": "magic, art, creativity, responsibility",
            "content": """
            <h1>The Magic Paintbrush</h1>
            
            <p>In a small village by the mountains lived a young girl named Mei. Mei loved to draw, but her family was too poor to afford art supplies. She would often draw in the dirt with sticks or use charcoal from the fire to sketch on scraps of paper.</p>
            
            <p>One night, an old man appeared in Mei's dream. "You have a kind heart and a creative spirit," he said. "Take this paintbrush. Use it wisely." When Mei woke up, she was surprised to find a beautiful paintbrush beside her pillow.</p>
            
            <p>Curious, Mei dipped the paintbrush in water and began to paint. To her amazement, whatever she painted came to life! She painted a fish, and it swam off the paper and into a bowl of water. She painted a butterfly, and it fluttered around her room before flying out the window.</p>
            
            <p>Mei was delighted with her magic paintbrush. She used it to help her village. When there was a drought, she painted rain clouds that brought gentle showers to water the crops. When winter came, she painted warm clothes for children who had none.</p>
            
            <p>News of Mei's magic paintbrush reached the greedy town official. "Bring me this girl and her paintbrush!" he commanded his guards. "With such a paintbrush, I could paint mountains of gold and silver!"</p>
            
            <p>When the guards brought Mei to the official, he demanded, "Paint me a mountain of gold!"</p>
            
            <p>Mei knew that the official would use the gold to make the villagers' lives even harder. So she nodded and said, "I will paint you a mountain of gold, but it must be painted over the sea, where there is room for such a large mountain."</p>
            
            <p>The official agreed and took Mei on his ship. When they were far from shore, Mei began to paint. First, she painted a mountain of gold in the distance. The official's eyes gleamed with greed as he ordered the captain to sail toward it.</p>
            
            <p>Then, Mei painted a strong wind that blew the ship toward the mountain. But just before she finished, she painted a large bird. The bird came to life, picked Mei up, and carried her back to shore, leaving the official sailing toward a mountain that would disappear as soon as he reached it.</p>
            
            <p>Back in her village, Mei continued to use her magic paintbrush to help others. She painted fruit trees that gave food to the hungry, wells that provided water during droughts, and bridges that connected isolated communities.</p>
            
            <p>Mei learned that the true magic wasn't in the paintbrush itself, but in how she chose to use it. The greatest power wasn't creating gold or riches, but bringing happiness and help to those in need.</p>
            """,
            "age_group": "All",
            "is_active": 1
        }
    ]
    
    # Create the stories
    for story_data in stories:
        if not frappe.db.exists("Bloomers Story", story_data["title"]):
            doc = frappe.new_doc("Bloomers Story")
            doc.update(story_data)
            doc.insert()
            frappe.db.commit()
            print(f"Created story: {story_data['title']}")
        else:
            print(f"Story already exists: {story_data['title']}")
    
    print("Story population completed!") 