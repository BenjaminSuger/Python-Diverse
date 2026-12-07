# given by the subject
ft_list = ["Hello", "tata!"]
ft_tuple = ("Hello", "toto!")
ft_set = {"Hello", "tutu!"}
ft_dict = {"Hello": "titi!"}

# my code starts here to transform each "containers"

ft_list[1] = "World!"

ft_tuple = ft_tuple[:1] + ("France!",)

# need to create an "ordered set" => the simpliest solution juste re write the str dunder
class OrderedSet(set):
    def __str__(self):
        return "{" + str(sorted(self))[1:-1] + "}"

ft_set.remove("tutu!")
ft_set.add("Paris!")
ft_set = OrderedSet(ft_set)

ft_dict["Hello"] = "42Paris!"

# print given by the subject
print(ft_list)
print(ft_tuple)
print(ft_set)
print(ft_dict)
