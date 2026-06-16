class NetflixAccount:

    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email, password):
        self.email = email
        self.__password = password
        self.__plan = "Basic"
        self.profiles = []


    @property
    def password(self):
        return "*" * len(self.__password)
    
    @password.setter
    def password(self, new_pass):
        if len(new_pass) < 6:
            raise ValueError("Mật khẩu phải có độ dài tối thiểu 6 kí tự")
        
        self.__password = new_pass

    @property
    def plan(self):
        return self.__plan
    
    @staticmethod
    def validate_email(email):
        if not "@" in email or "." not in email:
            return False
        return True
    
    @classmethod
    def update_max_profiles(cls, new_limit):
        cls.max_profiles = new_limit


    def add_profile(self, profile_name):

        if len(self.profiles) < NetflixAccount.max_profiles:

            self.profiles.append(profile_name)

        else:
            raise ValueError("Đã đạt giới hạn số lượng Profile trên tài khoản này")


    def upgrade_plan(self, new_plan):
        if new_plan in ["Basic", "Standard", "Premium"]:
            self.__plan = new_plan
            return True
        return False
    
    def display_infor(self):
        print(f"Email: {self.email}\n"
              f"Mật khẩu: {self.password}\n"
              f"Gói cước: {self.__plan}\n"
              f"Danh sách profile: {self.profiles}"
              )
        

current_account = None

def register_account(account):

    email = input("Nhập email: ")

    if not NetflixAccount.validate_email(email):
        print("Email không hợp lệ !")
        return
    
    

    account = NetflixAccount(email, "")

    try:
        password = input("Nhập mật khẩu: ")
        account.password = password
    except ValueError as e:
        print(e)
        return None

    print("Đăng kí tài khoản thành công ")
    return account

    
def add_profile(current_account):

    if current_account is None:
        print("Chưa có tài khoản !")
    else:
        
        profile = input("Nhập tên profile mới: ")

        try:

            current_account.add_profile(profile)
        
        except ValueError as e:
            print(e)
            return

        print("Thêm profile thành công")

def upgrade_plan(current_account):

    print("Các gói: Basic, Standard, Premium")
    choice = input("Hãy chọn gói: ").title()

    if not current_account.upgrade_plan(choice):
        print("Vui lòng nhập lại")
    else:
        print("Cập nhật thành công !")

def update_max_profiles():

    max = int(input("Nhập số lượng tối đa mới: "))

    NetflixAccount.update_max_profiles(max)
    print("Cập nhật thành công !")


if __name__ == "__main__":

    while True:

        print("""
===== NETFLIX ACCOUNT MANAGER =====
1. Đăng ký tài khoản mới
2. Xem thông tin tài khoản
3. Thêm người xem
4. Nâng cấp gói cước
5. Cập nhật chính sách Netflix
6. Thoát chương trình
===================================
""")
        
        choice = int(input("Chọn chức năng (1 - 6): "))

        match choice:

            case 1:
                current_account = register_account(current_account)

            case 2:
                if current_account is None:
                    print("Chưa có tài khoản !")
                else:
                    current_account.display_infor()

            case 3:
                add_profile(current_account)
            
            case 4:

                upgrade_plan(current_account)
            
            case 5:
                update_max_profiles()

            case 6:
                print("Thoát...")
                break

