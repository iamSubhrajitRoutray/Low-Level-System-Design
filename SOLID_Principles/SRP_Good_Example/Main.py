from User import USER

from User_Repo import UserRepository


user_obj = USER("Chiku", 24, "iamsubhrajit@gmail.com")

user_repo = UserRepository("UserDB", "root", "root")

user_obj.get_user_info()

user_repo.save_to_database(user_obj)