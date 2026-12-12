class KnowledgeBase:

    def __init__(self):

        # Format:
        # object: (category, description, purpose)

        self.objects = {

            # PEOPLE AND ANIMALS
            "person": ("Living Being", "A person is a human being.", "People communicate, learn, create and help others."),
            "bird": ("Animal", "A bird is a warm-blooded animal with feathers, wings and a beak.", "Birds use their wings to fly, and many build nests."),
            "cat": ("Animal", "A cat is a small domesticated mammal.", "Cats are popular companion animals."),
            "dog": ("Animal", "A dog is a domesticated mammal.", "Dogs can be companions, helpers and working animals."),
            "horse": ("Animal", "A horse is a large four-legged mammal.", "Horses can carry people and pull loads."),
            "sheep": ("Animal", "A sheep is a farm animal covered in wool.", "Sheep provide wool, which can be used to make clothing."),
            "cow": ("Animal", "A cow is a large farm animal.", "Cows provide milk and are important in agriculture."),
            "elephant": ("Animal", "An elephant is a very large land mammal with a long trunk.", "Elephants use their trunks to pick up food and drink water."),
            "bear": ("Animal", "A bear is a large mammal with a strong body.", "Many bears have an excellent sense of smell."),
            "zebra": ("Animal", "A zebra is an African animal with black and white stripes.", "Every zebra has a unique stripe pattern."),
            "giraffe": ("Animal", "A giraffe is a tall African mammal with a very long neck.", "Giraffes use their long necks to reach leaves high in trees."),

            # VEHICLES
            "bicycle": ("Vehicle", "A bicycle is a two-wheeled vehicle powered by pedalling.", "People ride bicycles for transport, exercise and fun."),
            "car": ("Vehicle", "A car is a road vehicle with four wheels.", "Cars help people travel between places."),
            "motorcycle": ("Vehicle", "A motorcycle is a motor-powered two-wheeled vehicle.", "Motorcycles are used for personal transportation."),
            "airplane": ("Vehicle", "An airplane is a powered aircraft with wings.", "Airplanes carry people and goods through the air."),
            "bus": ("Vehicle", "A bus is a large road vehicle designed to carry passengers.", "Buses help transport many people together."),
            "train": ("Vehicle", "A train is a series of connected railway vehicles.", "Trains transport passengers and goods over long distances."),
            "truck": ("Vehicle", "A truck is a motor vehicle designed to carry goods.", "Trucks transport products between locations."),
            "boat": ("Vehicle", "A boat is a vehicle designed to travel on water.", "Boats are used for transport, fishing and recreation."),

            # ROAD AND PUBLIC OBJECTS
            "traffic light": ("Road Safety", "A traffic light uses coloured signals to control road traffic.", "Red means stop, yellow means prepare, and green means go when safe."),
            "fire hydrant": ("Safety Equipment", "A fire hydrant is a connection point for supplying water to firefighters.", "Firefighters use hydrants to access water during emergencies."),
            "stop sign": ("Road Safety", "A stop sign is a road sign that tells drivers to stop.", "It helps prevent accidents at road intersections."),
            "parking meter": ("Public Equipment", "A parking meter is a device used to manage paid parking.", "It helps control parking time and collect parking fees."),
            "bench": ("Furniture", "A bench is a long seat designed for multiple people.", "Benches provide places to sit in parks and public spaces."),

            # PERSONAL AND TRAVEL ITEMS
            "backpack": ("Personal Item", "A backpack is a bag carried on the back.", "It helps people carry books, clothes and other belongings."),
            "umbrella": ("Daily Use Object", "An umbrella is a folding or fixed canopy supported by a frame.", "It protects people from rain and sunlight."),
            "handbag": ("Personal Item", "A handbag is a small bag used to carry personal belongings.", "People use handbags to carry everyday essentials."),
            "tie": ("Clothing", "A tie is a long piece of fabric worn around the neck.", "It is commonly worn as part of formal clothing."),
            "suitcase": ("Travel Item", "A suitcase is a container designed for carrying travel belongings.", "It helps people pack clothes and other items for journeys."),

            # SPORTS AND RECREATION
            "frisbee": ("Sports Equipment", "A frisbee is a flat flying disc.", "People throw and catch it during games."),
            "skis": ("Sports Equipment", "Skis are long pieces of equipment attached to boots.", "They help people glide over snow."),
            "snowboard": ("Sports Equipment", "A snowboard is a board used for sliding over snow.", "People use it for snowboarding sports."),
            "sports ball": ("Sports Equipment", "A sports ball is a ball used in games and physical activities.", "Different balls are designed for different sports."),
            "kite": ("Recreation", "A kite is a lightweight object that flies using wind and a tether.", "People fly kites for recreation."),
            "baseball bat": ("Sports Equipment", "A baseball bat is a long piece of equipment used to hit a baseball.", "Players use it to strike the ball."),
            "baseball glove": ("Sports Equipment", "A baseball glove is a padded glove used in baseball.", "It helps players catch the ball."),
            "skateboard": ("Sports Equipment", "A skateboard is a board with four small wheels.", "People ride it for transport and sports."),
            "surfboard": ("Sports Equipment", "A surfboard is a board used to ride ocean waves.", "Surfers balance on it while moving across waves."),
            "tennis racket": ("Sports Equipment", "A tennis racket has a handle and a stringed hitting surface.", "Players use it to hit a tennis ball."),

            # FOOD AND DRINK
            "bottle": ("Daily Use Object", "A bottle is a container used to hold liquids.", "Bottles store water, juice and other drinks."),
            "wine glass": ("Kitchenware", "A wine glass is a drinking glass with a stem and a bowl.", "It is designed for serving wine and other beverages."),
            "cup": ("Kitchenware", "A cup is a small container used for drinking.", "People use cups for water, milk, tea and other drinks."),
            "fork": ("Kitchenware", "A fork is an eating utensil with several prongs.", "It helps people pick up and eat food."),
            "knife": ("Kitchenware", "A knife is a tool with a sharp blade.", "Kitchen knives are used to cut and prepare food."),
            "spoon": ("Kitchenware", "A spoon is an eating utensil with a small bowl-shaped end.", "It is used for eating and serving food."),
            "bowl": ("Kitchenware", "A bowl is a round container with an open top.", "People use bowls to serve and eat food."),
            "banana": ("Fruit", "A banana is an edible fruit that grows in bunches.", "Bananas provide energy and contain potassium."),
            "apple": ("Fruit", "An apple is a round fruit that grows on trees.", "Apples contain fibre and other nutrients."),
            "sandwich": ("Food", "A sandwich is food made using bread with a filling.", "It is a convenient meal or snack."),
            "orange": ("Fruit", "An orange is a citrus fruit with a juicy interior.", "Oranges are a source of vitamin C."),
            "broccoli": ("Vegetable", "Broccoli is a green vegetable with edible flower buds.", "It provides fibre and several vitamins."),
            "carrot": ("Vegetable", "A carrot is a root vegetable, usually orange in colour.", "Carrots contain beta-carotene, which the body can convert into vitamin A."),
            "hot dog": ("Food", "A hot dog is a food made with a sausage in a sliced bun.", "It is commonly served as a quick snack."),
            "pizza": ("Food", "Pizza is a dish made with a bread base and toppings.", "It is commonly topped with sauce, cheese and vegetables or other ingredients."),
            "donut": ("Food", "A donut is a sweet fried or baked dough product.", "Donuts are often served as desserts or snacks."),
            "cake": ("Food", "A cake is a sweet baked food.", "Cakes are commonly served during celebrations."),

            # FURNITURE AND PLANTS
            "chair": ("Furniture", "A chair is a piece of furniture designed for sitting.", "People use chairs at home, school and work."),
            "couch": ("Furniture", "A couch is a long upholstered seat designed for multiple people.", "People use couches to sit and relax."),
            "potted plant": ("Plant", "A potted plant is a plant growing inside a container.", "Plants can decorate spaces and help create greener surroundings."),
            "bed": ("Furniture", "A bed is a piece of furniture designed for sleeping.", "People use beds for rest and sleep."),
            "dining table": ("Furniture", "A dining table is a table designed for eating meals.", "Families and friends use it to share meals."),
            "toilet": ("Sanitary Equipment", "A toilet is a sanitary fixture used for human waste disposal.", "It is an important part of hygiene and sanitation."),

            # ELECTRONICS AND APPLIANCES
            "tv": ("Electronic Device", "A television is an electronic device that displays video and audio.", "People use televisions for entertainment and information."),
            "laptop": ("Electronic Device", "A laptop is a portable personal computer.", "People use laptops for learning, programming and communication."),
            "mouse": ("Computer Accessory", "A computer mouse is a pointing device.", "It helps users move a pointer and interact with a computer."),
            "remote": ("Electronic Accessory", "A remote control is a device used to operate electronics from a distance.", "It can control devices such as televisions."),
            "keyboard": ("Computer Accessory", "A keyboard is an input device with keys.", "People use keyboards to type letters, numbers and commands."),
            "cell phone": ("Electronic Device", "A mobile phone is a portable electronic communication device.", "People use phones to communicate, take pictures and access information."),
            "microwave": ("Kitchen Appliance", "A microwave oven is an appliance that heats food using electromagnetic waves.", "It helps heat and cook food."),
            "oven": ("Kitchen Appliance", "An oven is an enclosed appliance used for heating and cooking food.", "People use ovens to bake, roast and cook meals."),
            "toaster": ("Kitchen Appliance", "A toaster is an appliance designed to toast bread.", "It uses heat to make bread crisp and brown."),
            "sink": ("Household Fixture", "A sink is a basin connected to a water supply and drain.", "People use sinks for washing hands, dishes and other items."),
            "refrigerator": ("Kitchen Appliance", "A refrigerator is an appliance that keeps food cool.", "It helps slow food spoilage and keeps ingredients fresh."),

            # LEARNING AND HOUSEHOLD OBJECTS
            "book": ("Learning Object", "A book contains written or illustrated information.", "Books help people learn, read stories and explore ideas."),
            "clock": ("Timekeeping Device", "A clock is a device used to measure and display time.", "It helps people organise their daily activities."),
            "vase": ("Household Decoration", "A vase is a container often used to display flowers.", "It can decorate rooms and hold flower arrangements."),
            "scissors": ("Tool", "Scissors are a cutting tool with two blades.", "People use scissors to cut paper, fabric and other materials."),
            "teddy bear": ("Toy", "A teddy bear is a soft stuffed toy shaped like a bear.", "Children often use teddy bears as toys and comfort objects."),
            "hair drier": ("Personal Care Appliance", "A hair drier is an electrical device that blows warm air.", "It helps dry wet hair."),
            "toothbrush": ("Personal Care Object", "A toothbrush is a small brush designed for cleaning teeth.", "People use it with toothpaste to maintain oral hygiene.")
        }

    # -----------------------------------------
    # NORMALIZE YOLO LABEL
    # -----------------------------------------

    def normalize_name(self, object_name):

        return " ".join(
            object_name.lower().strip().replace("_", " ").split()
        )

    # -----------------------------------------
    # GET OBJECT EXPLANATION
    # -----------------------------------------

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
            "purpose": purpose,
            "fun_fact": (
                f"Here's something interesting: {purpose}"
            ),
            "source": "local_knowledge"
        }

    # -----------------------------------------
    # GET SUPPORTED OBJECTS
    # -----------------------------------------

    def get_supported_objects(self):

        return sorted(self.objects.keys())

    # -----------------------------------------
    # CHECK OBJECT SUPPORT
    # -----------------------------------------

    def is_supported(self, object_name):

        return (
            self.normalize_name(object_name)
            in self.objects
        )
