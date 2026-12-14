class KnowledgeBase:

    def __init__(self):

        # Format:
        # object: (category, description, purpose)

        self.objects = {

            # =========================================
            # PEOPLE AND ANIMALS
            # =========================================

            "person": (
                "Living Being",
                "A person is a human being with a body and a mind. "
                "People can think, communicate, learn, solve problems "
                "and experience emotions. Each person has their own "
                "abilities, ideas and characteristics.",
                "People communicate with one another, learn new things, "
                "create inventions, build communities and help make the "
                "world a better place."
            ),

            "bird": (
                "Animal",
                "A bird is a warm-blooded animal with feathers, wings, "
                "two legs and a beak. Birds come in many different shapes, "
                "sizes and colours. Most birds have wings that help them "
                "fly, although some birds, such as penguins and ostriches, "
                "cannot fly.",
                "Birds use their wings to fly, search for food and escape "
                "danger. Many birds build nests, lay eggs and care for "
                "their young. Some birds also help spread seeds and "
                "control insect populations."
            ),

            "cat": (
                "Animal",
                "A cat is a small domesticated mammal with soft fur, "
                "sharp claws, pointed ears, whiskers and a long tail. "
                "Cats have excellent hearing and vision, especially in "
                "low light. They are curious animals and use their "
                "whiskers to sense nearby objects.",
                "Cats are popular companion animals. They enjoy exploring, "
                "playing, climbing and resting. Cats also use their natural "
                "hunting abilities to catch small animals."
            ),

            "dog": (
                "Animal",
                "A dog is a domesticated mammal belonging to the canine "
                "family. Dogs have four legs, a tail, a strong sense of "
                "smell and an excellent sense of hearing. They come in "
                "many breeds, sizes and colours. Dogs are known for their "
                "loyalty, intelligence and ability to learn commands.",
                "Dogs can be companions, helpers and working animals. "
                "They help people with activities such as guarding homes, "
                "searching for missing people, assisting people with "
                "disabilities and providing emotional companionship."
            ),

            "horse": (
                "Animal",
                "A horse is a large four-legged mammal with a long face, "
                "strong legs, hooves and a flowing mane and tail. Horses "
                "are herbivores, which means they mainly eat plants such "
                "as grass and hay. They are known for their speed, "
                "strength and ability to run.",
                "Horses have been used by humans for transportation, "
                "farming and carrying loads. Today, people also enjoy "
                "horse riding, racing and other equestrian activities."
            ),

            "sheep": (
                "Animal",
                "A sheep is a domesticated farm animal with a body "
                "usually covered in thick, curly wool. Sheep have four "
                "legs, hooves and a special digestive system that helps "
                "them digest grass and other plants. They often live "
                "together in groups called flocks.",
                "Sheep provide wool, which is used to make sweaters, "
                "blankets and other clothing. They also provide milk "
                "and meat in many parts of the world. Sheep are commonly "
                "raised on farms."
            ),

            "cow": (
                "Animal",
                "A cow is a large domesticated farm animal belonging "
                "to the cattle family. Cows have four legs, hooves, "
                "a long tail and a large body. They eat grass and other "
                "plants. Many cows have horns, although some breeds "
                "naturally do not.",
                "Cows provide milk, which is used to make products "
                "such as butter, cheese and yoghurt. They are also "
                "important animals in agriculture and farming."
            ),

            "elephant": (
                "Animal",
                "An elephant is one of the largest land mammals on "
                "Earth. It has a huge body, large ears, thick legs "
                "and a long flexible trunk. Elephants use their trunks "
                "to smell, breathe, drink water and pick up objects. "
                "Some elephants also have tusks made of ivory.",
                "Elephants use their trunks to collect food, drink "
                "water and communicate. They play an important role "
                "in nature by helping spread seeds and creating "
                "pathways through forests."
            ),

            "bear": (
                "Animal",
                "A bear is a large mammal with a strong body, thick "
                "fur, powerful legs and a short tail. Bears have an "
                "excellent sense of smell and strong claws. Different "
                "bear species live in forests, mountains and cold "
                "regions. Most bears are omnivores, meaning they eat "
                "both plants and animals.",
                "Bears search for food such as berries, fish, insects "
                "and other animals. They also help maintain the balance "
                "of ecosystems by spreading seeds and influencing "
                "animal populations."
            ),

            "zebra": (
                "Animal",
                "A zebra is a wild African mammal that looks similar "
                "to a horse but has distinctive black and white stripes. "
                "Every zebra has a unique stripe pattern, just like "
                "a human fingerprint. Zebras have strong legs and "
                "usually live in groups called herds.",
                "Zebras eat grass and other plants. Their grazing "
                "helps maintain grasslands and they are an important "
                "part of the African ecosystem."
            ),

            "giraffe": (
                "Animal",
                "A giraffe is the tallest living land animal in the "
                "world. It has an extremely long neck, long legs, "
                "a spotted coat and small horn-like structures on "
                "its head called ossicones. Its long neck helps it "
                "reach leaves high in trees.",
                "Giraffes mainly eat leaves from tall trees, especially "
                "acacia trees. By feeding on vegetation, they play "
                "a role in maintaining their natural habitat."
            ),

            "butterfly": (
                "Animal",
                "A butterfly is a beautiful insect with six legs, "
                "two antennae and four colourful wings. Butterflies "
                "begin their lives as tiny eggs, which hatch into "
                "caterpillars. The caterpillar later forms a chrysalis "
                "and transforms into an adult butterfly. This amazing "
                "process is called metamorphosis.",
                "Butterflies visit flowers to drink nectar. As they "
                "move from one flower to another, they can transfer "
                "pollen and help plants reproduce. Butterflies also "
                "play an important role in nature as part of the food "
                "chain."
            ),

            # =========================================
            # VEHICLES
            # =========================================

            "bicycle": (
                "Vehicle",
                "A bicycle is a two-wheeled vehicle powered by human "
                "pedalling. It usually has a frame, handlebars, a seat, "
                "two wheels, pedals, a chain and brakes. When a person "
                "pushes the pedals, the chain transfers movement to "
                "the rear wheel and makes the bicycle move.",
                "People ride bicycles for transportation, exercise, "
                "sports and recreation. Bicycles are an environmentally "
                "friendly way to travel because they do not require "
                "fuel or produce exhaust emissions."
            ),

            "car": (
                "Vehicle",
                "A car is a motor-powered road vehicle that usually "
                "has four wheels, seats, doors, windows and an engine "
                "or electric motor. Cars are available in many shapes "
                "and sizes. Some use petrol or diesel, while others "
                "run on electricity.",
                "Cars help people travel between homes, schools, "
                "workplaces and other destinations. They are also "
                "used to transport goods and provide emergency "
                "services."
            ),

            "motorcycle": (
                "Vehicle",
                "A motorcycle is a motor-powered two-wheeled vehicle. "
                "It generally has a seat, handlebars, an engine, "
                "wheels, brakes and a fuel tank or battery. Motorcycles "
                "are smaller than most cars and require the rider "
                "to balance the vehicle.",
                "Motorcycles are used for personal transportation, "
                "delivery services and recreational riding. Riders "
                "should wear helmets and follow traffic safety rules."
            ),

            "airplane": (
                "Vehicle",
                "An airplane is a powered aircraft with wings, a body "
                "called a fuselage, a tail and one or more engines. "
                "Its wings create lift when air moves around them, "
                "allowing the airplane to fly through the sky. "
                "Airplanes come in different sizes and designs.",
                "Airplanes carry passengers and goods over long "
                "distances. They are especially useful for travelling "
                "between countries and continents in a short amount "
                "of time."
            ),

            "bus": (
                "Vehicle",
                "A bus is a large road vehicle designed to carry "
                "many passengers. It usually has several rows of "
                "seats, large windows, doors and a powerful engine "
                "or electric motor. Some buses are designed for "
                "city travel, while others travel between cities.",
                "Buses provide public transportation and help many "
                "people travel together. They reduce the need for "
                "individual vehicles and can help reduce traffic "
                "congestion."
            ),

            "train": (
                "Vehicle",
                "A train is a series of connected railway vehicles "
                "that travel along metal tracks. It usually has a "
                "locomotive or powered units that move the train. "
                "Trains can have passenger coaches or goods wagons "
                "and may run using electricity or fuel.",
                "Trains transport passengers and goods over short "
                "and long distances. They are an important part "
                "of public transportation and connect towns, cities "
                "and regions."
            ),

            "truck": (
                "Vehicle",
                "A truck is a motor vehicle designed to carry heavy "
                "goods and materials. It usually has a strong frame, "
                "a driver's cabin and a large storage area or cargo "
                "container. Trucks come in different sizes depending "
                "on the type of goods they carry.",
                "Trucks transport products such as food, furniture, "
                "building materials and other supplies between "
                "factories, warehouses, shops and homes."
            ),

            "boat": (
                "Vehicle",
                "A boat is a watercraft designed to travel on water. "
                "It can have a pointed front, a body called a hull "
                "and different methods of movement, such as oars, "
                "sails or an engine. Boats come in many sizes, "
                "from small fishing boats to large vessels.",
                "Boats are used for transportation, fishing, rescue "
                "operations and recreation. They help people travel "
                "across rivers, lakes and oceans."
            ),

            # =========================================
            # ROAD AND PUBLIC OBJECTS
            # =========================================

            "traffic light": (
                "Road Safety",
                "A traffic light is an electronic signal system "
                "usually placed at road intersections. It uses "
                "three coloured lights: red, yellow and green. "
                "These lights tell drivers and pedestrians when "
                "to stop, prepare or move.",
                "Traffic lights help organise vehicles and people "
                "on roads. Red means stop, yellow means prepare "
                "to stop when safe, and green means go when the "
                "road is clear. They help prevent road accidents."
            ),

            "fire hydrant": (
                "Safety Equipment",
                "A fire hydrant is a special water connection "
                "usually installed along streets and public areas. "
                "It is connected to a water supply system and has "
                "outlets where firefighters can attach hoses.",
                "Firefighters use fire hydrants to access large "
                "amounts of water during emergencies. This water "
                "helps them control and extinguish fires."
            ),

            "stop sign": (
                "Road Safety",
                "A stop sign is a red, eight-sided road sign with "
                "the word STOP written in white letters. It is "
                "usually placed at road intersections where "
                "drivers need to stop before continuing.",
                "A stop sign tells drivers to bring their vehicles "
                "to a complete stop. It helps drivers check for "
                "other vehicles and pedestrians before moving "
                "forward safely."
            ),

            "parking meter": (
                "Public Equipment",
                "A parking meter is a device installed near parking "
                "spaces. It may have a digital screen, buttons "
                "and a payment system. Some parking meters accept "
                "coins, cards or digital payments.",
                "Parking meters manage paid parking spaces by "
                "recording how long a vehicle is allowed to park. "
                "They help organise parking and reduce misuse "
                "of public parking areas."
            ),

            "bench": (
                "Furniture",
                "A bench is a long seat designed for two or more "
                "people. It can be made from wood, metal, plastic "
                "or concrete. Benches are commonly found in parks, "
                "gardens, schools and public spaces.",
                "Benches provide comfortable places for people "
                "to sit, relax, wait or enjoy their surroundings."
            ),

            # =========================================
            # PERSONAL AND TRAVEL ITEMS
            # =========================================

            "backpack": (
                "Personal Item",
                "A backpack is a bag designed to be carried on "
                "a person's back using two shoulder straps. It "
                "usually contains one or more compartments and "
                "may have zippers, pockets and padded sections. "
                "Backpacks come in different sizes and designs.",
                "People use backpacks to carry books, notebooks, "
                "laptops, clothes, water bottles and other personal "
                "belongings. Students commonly use them to carry "
                "school supplies."
            ),

            "umbrella": (
                "Daily Use Object",
                "An umbrella is a portable device with a folding "
                "canopy supported by a frame and a central shaft. "
                "Its canopy is usually made from waterproof fabric. "
                "It can be opened and closed using a handle or "
                "sliding mechanism.",
                "Umbrellas protect people from rain and sunlight. "
                "They are useful during rainy weather and when "
                "walking outdoors on sunny days."
            ),

            "handbag": (
                "Personal Item",
                "A handbag is a small or medium-sized bag used "
                "to carry personal belongings. It may have handles, "
                "shoulder straps, zippers and several compartments. "
                "Handbags are available in many materials, shapes "
                "and colours.",
                "People use handbags to carry everyday essentials "
                "such as wallets, keys, phones, documents and "
                "other personal items."
            ),

            "tie": (
                "Clothing",
                "A tie is a long piece of fabric worn around "
                "the neck, usually with a shirt and formal clothing. "
                "It is commonly tied into a knot below the collar. "
                "Ties are available in many colours, patterns "
                "and materials.",
                "Ties are commonly worn as part of formal or "
                "professional clothing. They are also used in "
                "school uniforms and special occasions."
            ),

            "suitcase": (
                "Travel Item",
                "A suitcase is a travel container with a strong "
                "outer covering, a handle and usually a zipper "
                "or locking system. Many modern suitcases have "
                "wheels that make them easier to move. They come "
                "in different sizes.",
                "People use suitcases to pack and carry clothes, "
                "shoes, toiletries and other belongings while "
                "travelling. They help keep luggage organised."
            ),

            # =========================================
            # SPORTS AND RECREATION
            # =========================================

            "frisbee": (
                "Sports Equipment",
                "A frisbee is a lightweight, flat, circular flying "
                "disc, usually made from plastic. Its curved shape "
                "helps it glide through the air when someone "
                "throws it with a spinning motion.",
                "People throw and catch frisbees during outdoor "
                "games and recreational activities. Frisbee is "
                "also used in organised sports such as Ultimate."
            ),

            "skis": (
                "Sports Equipment",
                "Skis are long, narrow pieces of equipment attached "
                "to special boots. They are designed to glide "
                "over snow. Ski equipment usually includes two "
                "skis and may include poles for balance and movement.",
                "People use skis to move down snowy slopes and "
                "across snowy landscapes. Skiing is a popular "
                "winter sport and recreational activity."
            ),

            "snowboard": (
                "Sports Equipment",
                "A snowboard is a long, flat board designed for "
                "sliding over snow. A rider attaches both feet "
                "to the board using bindings and balances while "
                "moving down a snowy slope.",
                "People use snowboards for snowboarding, a winter "
                "sport that involves sliding, turning and performing "
                "moves on snow-covered mountains."
            ),

            "sports ball": (
                "Sports Equipment",
                "A sports ball is a rounded object used in many "
                "games and physical activities. Sports balls come "
                "in different sizes, weights and materials. "
                "Examples include footballs, basketballs, tennis "
                "balls and volleyballs.",
                "Sports balls are used for activities such as "
                "kicking, throwing, catching, bouncing and hitting. "
                "They help people enjoy sports, exercise and "
                "team games."
            ),

            "kite": (
                "Recreation",
                "A kite is a lightweight object made from materials "
                "such as paper, fabric or plastic stretched over "
                "a frame. It is attached to a long string and "
                "designed to fly when wind passes over its surface.",
                "People fly kites for fun and recreation. Kite "
                "flying is a popular outdoor activity that helps "
                "people understand wind and movement."
            ),

            "baseball bat": (
                "Sports Equipment",
                "A baseball bat is a long, solid piece of equipment "
                "usually made from wood or metal. It has a handle "
                "and a wider hitting end. Players hold the handle "
                "to swing the bat.",
                "Baseball players use bats to hit a ball thrown "
                "by the pitcher. Hitting the ball helps the batting "
                "team score runs."
            ),

            "baseball glove": (
                "Sports Equipment",
                "A baseball glove is a specially designed padded "
                "glove with a large pocket between its fingers "
                "and thumb. It is usually made from leather or "
                "synthetic materials and comes in different sizes.",
                "Baseball players wear gloves to catch and hold "
                "the ball safely during a game. The glove makes "
                "catching easier and protects the player's hand."
            ),

            "skateboard": (
                "Sports Equipment",
                "A skateboard is a flat wooden or composite board "
                "with four small wheels attached underneath using "
                "metal trucks. It has a rough upper surface that "
                "helps riders keep their feet in place.",
                "People ride skateboards for transportation, "
                "recreation and sports. Skateboarding includes "
                "activities such as balancing, turning, jumping "
                "and performing tricks."
            ),

            "surfboard": (
                "Sports Equipment",
                "A surfboard is a long, lightweight board designed "
                "for riding ocean waves. It usually has a pointed "
                "front, a flat or curved surface and fins underneath "
                "to help with direction and stability.",
                "Surfers use surfboards to balance and move across "
                "the surface of ocean waves. Surfing is a water "
                "sport that requires balance and coordination."
            ),

            "tennis racket": (
                "Sports Equipment",
                "A tennis racket is a sports instrument with a "
                "handle and a frame containing tightly stretched "
                "strings. The strings form a hitting surface that "
                "allows players to strike a tennis ball.",
                "Tennis players use rackets to hit the ball over "
                "the net and into the opponent's side of the court. "
                "Rackets are also used in other racket sports "
                "with different designs."
            ),

            # =========================================
            # FOOD AND DRINK
            # =========================================

            "bottle": (
                "Daily Use Object",
                "A bottle is a container with a narrow opening "
                "and a body designed to hold liquids. Bottles "
                "can be made from plastic, glass or metal and "
                "may have a cap or lid to prevent spills.",
                "People use bottles to store and carry liquids "
                "such as water, juice and other beverages. Reusable "
                "bottles can help reduce single-use plastic waste."
            ),

            "wine glass": (
                "Kitchenware",
                "A wine glass is a drinking glass that usually "
                "has a rounded bowl, a narrow stem and a flat "
                "base. It is commonly made from glass or crystal. "
                "Different shapes are designed for different "
                "types of beverages.",
                "Wine glasses are designed for serving wine and "
                "other beverages. Their shape helps people hold "
                "the glass by its stem and observe the drink."
            ),

            "cup": (
                "Kitchenware",
                "A cup is a small container with an open top "
                "used for drinking liquids. It may have a handle "
                "and can be made from ceramic, glass, plastic "
                "or metal. Cups come in different sizes and shapes.",
                "People use cups to drink water, milk, tea, coffee "
                "and other beverages. They are common household "
                "and kitchen items."
            ),

            "fork": (
                "Kitchenware",
                "A fork is an eating utensil with a handle and "
                "several pointed prongs at one end. Forks are "
                "usually made from metal, although plastic and "
                "wooden versions also exist.",
                "People use forks to pick up, hold and eat food. "
                "They are commonly used while eating meals and "
                "serving certain dishes."
            ),

            "knife": (
                "Kitchenware",
                "A knife is a tool with a handle and a sharp "
                "blade. Kitchen knives are usually made from "
                "metal and come in different shapes and sizes. "
                "Some are designed for cutting vegetables, "
                "bread or other ingredients.",
                "Kitchen knives help people prepare food by "
                "cutting, slicing and chopping ingredients. "
                "They should always be handled carefully by "
                "adults or under adult supervision."
            ),

            "spoon": (
                "Kitchenware",
                "A spoon is an eating utensil with a handle "
                "and a small bowl-shaped end. It can be made "
                "from metal, plastic or wood and comes in "
                "different sizes.",
                "People use spoons to eat foods such as soup, "
                "rice and desserts. They are also used for "
                "mixing and serving ingredients."
            ),

            "bowl": (
                "Kitchenware",
                "A bowl is a round container with an open top "
                "and curved sides. It can be made from ceramic, "
                "glass, metal, wood or plastic. Bowls are available "
                "in different sizes and depths.",
                "People use bowls to prepare, serve and eat food. "
                "They are commonly used for meals such as soup, "
                "cereal, rice and salads."
            ),

            "banana": (
                "Fruit",
                "A banana is an edible fruit that grows in bunches "
                "on large tropical plants. It usually has a long, "
                "curved shape and a yellow peel when ripe. Inside, "
                "the fruit is soft, sweet and usually pale in colour. "
                "Bananas contain natural sugars, fibre and potassium.",
                "Bananas provide energy and are eaten as snacks "
                "or used in smoothies, desserts and other recipes. "
                "They are a nutritious part of a balanced diet."
            ),

            "apple": (
                "Fruit",
                "An apple is a round or slightly oval fruit that "
                "grows on apple trees. Apples can have red, green "
                "or yellow skin and usually contain crisp, juicy "
                "flesh with small seeds inside. Their taste can "
                "be sweet or slightly sour.",
                "People eat apples fresh or use them to prepare "
                "juice, pies, salads and other foods. Apples "
                "contain fibre and other nutrients."
            ),

            "sandwich": (
                "Food",
                "A sandwich is a food item commonly made using "
                "two slices of bread with a filling placed between "
                "them. The filling may include vegetables, cheese, "
                "eggs or other ingredients. Sandwiches come in "
                "many different varieties.",
                "Sandwiches are convenient meals or snacks. "
                "They provide a way to combine different food "
                "ingredients in one easy-to-carry meal."
            ),

            "orange": (
                "Fruit",
                "An orange is a round citrus fruit with bright "
                "orange-coloured skin. Inside, it contains juicy "
                "segments separated by thin membranes. Oranges "
                "usually have a sweet and slightly sour taste "
                "and are rich in vitamin C.",
                "People eat oranges fresh or use them to prepare "
                "juice, desserts and other foods. They provide "
                "vitamin C and other nutrients that support "
                "normal body functions."
            ),

            "broccoli": (
                "Vegetable",
                "Broccoli is a green vegetable with a thick stem "
                "and a cluster of small edible flower buds at "
                "the top. It belongs to the cabbage family. "
                "Its flower-like head is usually dark green "
                "and is made up of many tiny buds.",
                "Broccoli is used in salads, soups and cooked "
                "dishes. It provides fibre, vitamins and other "
                "nutrients that form part of a balanced diet."
            ),

            "carrot": (
                "Vegetable",
                "A carrot is a root vegetable that usually has "
                "a long, tapered shape and an orange colour. "
                "Some varieties can also be purple, yellow, "
                "red or white. Carrots have a crunchy texture "
                "and a naturally sweet taste.",
                "Carrots can be eaten raw or cooked in different "
                "dishes. They contain beta-carotene, which the "
                "body can convert into vitamin A."
            ),

            "hot dog": (
                "Food",
                "A hot dog is a food made using a cooked sausage "
                "placed inside a sliced bread roll. It may be "
                "served with toppings such as mustard, ketchup "
                "and vegetables. Hot dogs are commonly sold "
                "at food stalls and sporting events.",
                "Hot dogs are commonly served as quick meals "
                "or snacks. They are one example of a food "
                "that combines bread with a filling."
            ),

            "pizza": (
                "Food",
                "Pizza is a popular dish made using a flat "
                "bread base covered with sauce and different "
                "toppings. Common toppings include cheese, "
                "tomatoes and vegetables. Pizza is usually "
                "baked in an oven and cut into slices.",
                "Pizza is eaten as a meal or shared during "
                "gatherings. Different regions and cultures "
                "have developed their own pizza styles and toppings."
            ),

            "donut": (
                "Food",
                "A donut is a sweet food made from dough that "
                "is usually fried or baked. Many donuts have "
                "a round shape with a hole in the centre, "
                "although some are filled with cream or jam. "
                "They may be covered with icing or sugar.",
                "Donuts are commonly eaten as desserts or snacks. "
                "They are often served with tea, coffee or other "
                "beverages."
            ),

            "cake": (
                "Food",
                "A cake is a sweet baked food commonly made "
                "using flour, sugar, eggs and other ingredients. "
                "Cakes can have different flavours, shapes "
                "and sizes. They are often decorated with "
                "cream, icing, fruit or chocolate.",
                "Cakes are commonly served during birthdays, "
                "celebrations and special occasions. They can "
                "also be enjoyed as desserts."
            ),

            # =========================================
            # FURNITURE AND PLANTS
            # =========================================

            "chair": (
                "Furniture",
                "A chair is a piece of furniture designed "
                "for one person to sit on. It usually has "
                "a seat, a backrest and four legs, although "
                "some chairs have wheels or a different "
                "supporting structure. Chairs can be made "
                "from wood, plastic or metal.",
                "People use chairs at home, school, offices "
                "and other places. They provide support "
                "while sitting, studying, eating or working."
            ),

            "couch": (
                "Furniture",
                "A couch is a long, comfortable piece of "
                "furniture designed for several people to "
                "sit on. It usually has a padded seat, "
                "a backrest and armrests. Couches are "
                "often covered with fabric or leather.",
                "People use couches to sit, relax, read, "
                "watch television and spend time with family "
                "and friends."
            ),

            "potted plant": (
                "Plant",
                "A potted plant is a living plant growing "
                "inside a container filled with soil or "
                "another growing material. It may have "
                "leaves, stems, flowers or fruits depending "
                "on its species. The pot holds the plant "
                "and provides space for its roots.",
                "People grow potted plants for decoration, "
                "gardening and learning about nature. Plants "
                "use sunlight, water and carbon dioxide "
                "to make their own food through photosynthesis."
            ),

            "bed": (
                "Furniture",
                "A bed is a piece of furniture designed "
                "for sleeping and resting. It usually "
                "has a frame, a mattress and bedding "
                "such as pillows, sheets and blankets. "
                "Beds are available in different sizes.",
                "People use beds to rest and sleep. Good "
                "sleep helps the body recover and supports "
                "normal growth, learning and daily activities."
            ),

            "dining table": (
                "Furniture",
                "A dining table is a flat-surfaced piece "
                "of furniture supported by legs or another "
                "base. It is usually placed in a dining "
                "room or kitchen and comes in different "
                "shapes, sizes and materials.",
                "Families and friends use dining tables "
                "to share meals, serve food and spend "
                "time together."
            ),

            "toilet": (
                "Sanitary Equipment",
                "A toilet is a sanitary fixture designed "
                "to collect and dispose of human waste. "
                "Modern toilets usually have a bowl, "
                "a seat, a flushing system and a connection "
                "to a waste disposal system.",
                "Toilets are an important part of hygiene "
                "and sanitation. Proper toilet facilities "
                "help protect people and communities "
                "from the spread of diseases."
            ),

            # =========================================
            # ELECTRONICS AND APPLIANCES
            # =========================================

            "tv": (
                "Electronic Device",
                "A television, commonly called a TV, is "
                "an electronic device with a screen that "
                "displays moving pictures and produces "
                "sound. Modern televisions often use "
                "flat screens and can connect to the "
                "internet and other devices.",
                "People use televisions to watch educational "
                "programmes, news, movies, sports and "
                "entertainment. They can also be used "
                "to display information."
            ),

            "laptop": (
                "Electronic Device",
                "A laptop is a portable personal computer "
                "with a built-in screen, keyboard, touchpad "
                "and rechargeable battery. It can be "
                "folded closed for carrying. Laptops "
                "come in different sizes and performance levels.",
                "People use laptops for learning, programming, "
                "writing documents, browsing the internet, "
                "creating designs and communicating with others."
            ),

            "mouse": (
                "Computer Accessory",
                "A computer mouse is a small pointing device "
                "that can be moved across a surface. It "
                "usually has buttons and a scrolling wheel. "
                "Many modern mice use optical or laser "
                "sensors to detect movement.",
                "A mouse helps users move the pointer on "
                "a computer screen, select items, click "
                "buttons, drag files and interact with "
                "software."
            ),

            "remote": (
                "Electronic Accessory",
                "A remote control is a small electronic "
                "device with buttons used to operate "
                "another device from a distance. Many "
                "remotes use infrared signals or wireless "
                "technology to communicate with electronics.",
                "People use remote controls to operate "
                "devices such as televisions, air conditioners "
                "and other electronic equipment without "
                "touching the main device."
            ),

            "keyboard": (
                "Computer Accessory",
                "A keyboard is an input device containing "
                "keys arranged in rows. It usually includes "
                "letters, numbers, symbols and special "
                "function keys. Computer keyboards may "
                "be wired or wireless.",
                "People use keyboards to type text, enter "
                "numbers, write code and give commands "
                "to computers and other electronic devices."
            ),

            "cell phone": (
                "Electronic Device",
                "A cell phone or mobile phone is a portable "
                "electronic device used for wireless "
                "communication. Modern smartphones have "
                "touchscreens, cameras, microphones, "
                "speakers and internet connectivity.",
                "People use mobile phones to make calls, "
                "send messages, take photographs, access "
                "information, use applications and "
                "communicate with others."
            ),

            "microwave": (
                "Kitchen Appliance",
                "A microwave oven is an electrical kitchen "
                "appliance with an enclosed cooking space. "
                "It uses electromagnetic waves called "
                "microwaves to heat food. It usually has "
                "a door, control panel and rotating plate.",
                "People use microwave ovens to heat food, "
                "defrost frozen ingredients and prepare "
                "certain meals quickly. They should be "
                "used according to safety instructions."
            ),

            "oven": (
                "Kitchen Appliance",
                "An oven is an enclosed appliance used "
                "for heating and cooking food. It may "
                "use electricity or gas to produce heat. "
                "Ovens usually have a door, shelves "
                "and temperature controls.",
                "People use ovens to bake cakes, roast "
                "vegetables, cook meals and prepare "
                "different types of food."
            ),

            "toaster": (
                "Kitchen Appliance",
                "A toaster is a small electrical appliance "
                "with slots where slices of bread are "
                "placed. It uses heating elements to "
                "warm and brown the bread. Many toasters "
                "have settings to control how dark "
                "the toast becomes.",
                "People use toasters to prepare crispy "
                "toast for breakfast and snacks. They "
                "should be handled carefully because "
                "the appliance becomes hot."
            ),

            "sink": (
                "Household Fixture",
                "A sink is a basin with a tap and a drain. "
                "It is commonly made from stainless steel, "
                "ceramic or other water-resistant materials. "
                "Sinks are usually connected to a water "
                "supply and drainage system.",
                "People use sinks to wash their hands, "
                "clean dishes, wash food and perform "
                "other cleaning activities."
            ),

            "refrigerator": (
                "Kitchen Appliance",
                "A refrigerator is an electrical appliance "
                "that keeps food and drinks cool. It usually "
                "has insulated compartments, shelves, "
                "a cooling system and a door. Many "
                "refrigerators also have a freezer section.",
                "Refrigerators help keep food fresh for "
                "longer by slowing the growth of many "
                "microorganisms. People use them to "
                "store fruits, vegetables, milk, drinks "
                "and other food items."
            ),

            # =========================================
            # LEARNING AND HOUSEHOLD OBJECTS
            # =========================================

            "book": (
                "Learning Object",
                "A book is a collection of written, printed "
                "or illustrated pages joined together "
                "inside a cover. Books can contain stories, "
                "pictures, facts, lessons and information "
                "about many different subjects.",
                "Books help people learn new things, "
                "develop reading skills, explore ideas "
                "and enjoy stories. They are important "
                "learning resources in schools and libraries."
            ),

            "clock": (
                "Timekeeping Device",
                "A clock is a device used to measure "
                "and display time. Traditional clocks "
                "may have a round face with numbers "
                "and moving hands, while digital clocks "
                "display time using electronic numbers.",
                "Clocks help people know the time and "
                "organise their daily activities. They "
                "are used in homes, schools, workplaces "
                "and public places."
            ),

            "vase": (
                "Household Decoration",
                "A vase is a container that is often "
                "made from glass, ceramic, metal or "
                "other materials. It can have different "
                "shapes, colours and decorative patterns. "
                "Many vases have a wide body and a "
                "narrow opening.",
                "People commonly use vases to hold and "
                "display flowers. They can also be "
                "used as decorative objects in homes "
                "and other spaces."
            ),

            "scissors": (
                "Tool",
                "Scissors are a cutting tool made from "
                "two metal blades connected by a central "
                "pivot. They usually have two handles "
                "with finger holes. When the handles "
                "are squeezed, the blades move together "
                "to cut materials.",
                "People use scissors to cut paper, fabric "
                "and other materials. Sharp scissors "
                "should be handled carefully and used "
                "under adult supervision when necessary."
            ),

            "teddy bear": (
                "Toy",
                "A teddy bear is a soft stuffed toy shaped "
                "like a bear. It is usually made from "
                "fabric and filled with soft materials. "
                "It commonly has a round head, ears, "
                "arms, legs and stitched facial features.",
                "Children often use teddy bears as toys, "
                "comfort objects and companions during "
                "playtime and rest."
            ),

            "hair drier": (
                "Personal Care Appliance",
                "A hair drier is an electrical device "
                "that blows warm or cool air through "
                "a nozzle. It usually contains a fan "
                "and a heating element inside its body. "
                "Some models have different temperature "
                "and speed settings.",
                "People use hair driers to remove moisture "
                "from wet hair and help it dry more "
                "quickly. They should be kept away "
                "from water while being used."
            ),

            "toothbrush": (
                "Personal Care Object",
                "A toothbrush is a small cleaning tool "
                "with a handle and a head containing "
                "soft or medium bristles. It is usually "
                "made from plastic and is available "
                "in different sizes for children and adults.",
                "People use toothbrushes with toothpaste "
                "to clean their teeth and remove food "
                "particles and plaque. Brushing regularly "
                "helps maintain good oral hygiene."
            )
        }

        # Facts are separate from purposes to avoid repeating information.
        self.fun_facts = {
            "person": "Humans are the only living species known to create complex written languages.",
            "bird": "A hummingbird can fly backwards, unlike most other birds.",
            "cat": "A cat's whiskers help it judge whether it can fit through a narrow opening.",
            "dog": "A dog's nose print is unique, much like a human fingerprint.",
            "horse": "Horses can sleep both standing up and lying down.",
            "sheep": "Sheep can recognise and remember the faces of other sheep.",
            "cow": "Cows have a wide field of vision because their eyes are positioned on the sides of their heads.",
            "elephant": "Elephants can recognise themselves in a mirror, a skill shown by only a few animals.",
            "bear": "Some bears can remember the location of food sources across large areas.",
            "zebra": "Zebra stripes may help confuse biting flies.",
            "giraffe": "A giraffe's tongue can be around 45 centimetres long.",
            "butterfly": "Butterflies taste with sensors on their feet.",
            "bicycle": "The first widely recognised bicycles did not have pedals.",
            "car": "The first practical petrol-powered cars appeared in the late nineteenth century.",
            "motorcycle": "The earliest motorcycles were developed by adding an engine to a bicycle.",
            "airplane": "Airplane wings are shaped to help generate the lift needed for flight.",
            "bus": "The word 'bus' comes from the Latin word 'omnibus', meaning 'for everyone'.",
            "train": "Steel wheels on steel rails allow trains to move with relatively little rolling resistance.",
            "truck": "Some specialised trucks are built to carry loads too heavy for ordinary roads.",
            "boat": "A boat floats because it displaces enough water to support its weight.",
            "traffic light": "The first traffic signals used before electric lights were operated manually.",
            "fire hydrant": "Hydrants are often painted or marked so firefighters can identify their water supply.",
            "stop sign": "The familiar eight-sided shape helps drivers recognise a stop sign from behind.",
            "parking meter": "Early parking meters were mechanical devices that measured paid parking time.",
            "bench": "Public benches are often designed with materials that can withstand outdoor weather.",
            "backpack": "A well-fitted backpack distributes its load across the shoulders and back.",
            "umbrella": "The word 'umbrella' comes from a Latin word meaning shade.",
            "handbag": "Handbags can include small compartments designed to keep everyday items organised.",
            "tie": "A common necktie knot is called the Four-in-Hand knot.",
            "suitcase": "Wheeled suitcases became widely popular during the late twentieth century.",
            "frisbee": "A spinning flying disc stays stable because of angular momentum.",
            "skis": "Modern skis often have curved edges that help skiers turn.",
            "snowboard": "Snowboards became popular as a recreational sport during the late twentieth century.",
            "sports ball": "Different ball sports use different air pressures to create the right bounce or flight.",
            "kite": "Kites have been used for centuries for recreation and scientific experiments.",
            "baseball bat": "The hitting area of a baseball bat is often called the barrel.",
            "baseball glove": "Baseball gloves are shaped differently depending on the player's fielding position.",
            "skateboard": "The small metal parts connecting skateboard wheels to the deck are called trucks.",
            "surfboard": "Surfboards use fins to help riders steer and maintain direction on a wave.",
            "tennis racket": "The strings of a tennis racket can be made from natural gut or synthetic materials.",
            "bottle": "The narrow neck of many bottles makes pouring easier and helps control the flow of liquid.",
            "wine glass": "The bowl shape of a wine glass can influence how a drink's aromas reach the nose.",
            "cup": "Some measuring cups have markings that show volume in millilitres or fluid ounces.",
            "fork": "The number and shape of a fork's prongs can vary depending on its intended use.",
            "knife": "A knife's blade shape is designed to suit a particular cutting task.",
            "spoon": "The spoon's bowl-shaped end makes it useful for carrying liquids as well as solid food.",
            "bowl": "The curved sides of a bowl help keep food from spilling over its edge.",
            "banana": "Bananas are botanically classified as berries.",
            "apple": "Apple seeds contain compounds that can release a small amount of cyanide when crushed and digested.",
            "sandwich": "The sandwich is named after John Montagu, the fourth Earl of Sandwich.",
            "orange": "An orange tree can produce fragrant flowers as well as fruit.",
            "broccoli": "The part of broccoli most often eaten is an immature flower head.",
            "carrot": "Carrots were originally cultivated in several colours, including purple and yellow.",
            "hot dog": "The name 'hot dog' became popular in the United States in the late nineteenth century.",
            "pizza": "The modern style of pizza is strongly associated with Naples, Italy.",
            "donut": "Some early doughnuts were made without the hole found in many ring-shaped versions today.",
            "cake": "Baking powder and baking soda help many cakes rise by producing gas bubbles in the batter.",
            "chair": "The design of a chair changes how it supports a person's posture.",
            "couch": "The word 'sofa' is often used for the same kind of seating as a couch.",
            "potted plant": "A plant's roots need both water and air spaces in the growing material.",
            "bed": "The mattress and pillow materials can affect how comfortable a bed feels.",
            "dining table": "Round dining tables can make it easier for everyone seated to see one another.",
            "toilet": "Many modern toilets use a water trap that helps block unpleasant sewer gases.",
            "tv": "A television screen creates images by displaying many tiny picture elements called pixels.",
            "laptop": "The hinge lets a laptop fold while keeping its screen and keyboard connected.",
            "mouse": "The first computer mouse prototypes used a small ball to detect movement.",
            "remote": "Many infrared remote controls send commands using pulses of invisible light.",
            "keyboard": "The QWERTY layout was developed for early typewriters.",
            "cell phone": "The first handheld mobile phone call was made in 1973.",
            "microwave": "Microwave ovens heat food by causing certain molecules, especially water molecules, to move.",
            "oven": "An oven thermometer can help check whether the inside temperature matches the setting.",
            "toaster": "A pop-up toaster uses a timer or sensor to stop heating at the selected setting.",
            "sink": "The curved pipe beneath many sinks is called a P-trap or U-bend.",
            "refrigerator": "A refrigerator removes heat from its inside compartment and releases it into the surrounding room.",
            "book": "The pages of a printed book are usually gathered into sections before binding.",
            "clock": "A traditional clock's minute hand completes one full turn every hour.",
            "vase": "A vase with a narrow neck can help hold flower stems upright.",
            "scissors": "Scissors work as a pair of levers that rotate around their central pivot.",
            "teddy bear": "The teddy bear was named after United States President Theodore 'Teddy' Roosevelt.",
            "hair drier": "A hair drier moves air across a heating element and directs the warm air through its nozzle.",
            "toothbrush": "Dentists commonly recommend replacing a toothbrush when its bristles become worn."
        }

    # =========================================
    # NORMALIZE YOLO LABEL
    # =========================================

    def normalize_name(self, object_name):

        return " ".join(
            object_name.lower().strip().replace("_", " ").split()
        )

    # =========================================
    # GET OBJECT EXPLANATION
    # =========================================

    def get_explanation(self, object_name):

        key = self.normalize_name(object_name)

        information = self.objects.get(key)

        if information is None:

            return {
                "found": False,
                "name": object_name,
                "category": "Unknown",
                "description": (
                    f"I detected something labelled {object_name}, "
                    "but I cannot confidently explain it yet."
                ),
                "short_description": (
                    f"I detected something labelled {object_name}."
                ),
                "purpose": "",
                "fun_fact": "",
                "source": "fallback"
            }

        category, description, purpose = information

        return {
            "found": True,
            "name": key.title(),
            "category": category,
            "description": description,
            "short_description": (
                description.split(".")[0].strip() + "."
                if description else ""
            ),
            "purpose": purpose,
            "fun_fact": self.fun_facts.get(
                key, "There is more to discover about this object."
            ),
            "source": "local_knowledge"
        }

    # =========================================
    # GET SUPPORTED OBJECTS
    # =========================================

    def get_supported_objects(self):

        return sorted(self.objects.keys())

    # =========================================
    # CHECK OBJECT SUPPORT
    # =========================================

    def is_supported(self, object_name):

        return (
            self.normalize_name(object_name)
            in self.objects
        )
