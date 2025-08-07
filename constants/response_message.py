

class CreateUser:
    UNSUCCESS = {'success': False, 'message': 'Email, password and name are required fields'}
    EXIST_EMAIL = {'success': False, 'message': 'User already exists'}


class ChangeUser:
    UNSUCCESS = {"success": False, "message": "You should be authorised"}


class LoginUser:
    UNSUCCESS = {"success": False, "message": "email or password are incorrect"}
    SUCCESS_KEY = ["success", "accessToken", "refreshToken", "user"]


class DeleteUser:
    SUCCESS = {'success': True, 'message': 'User successfully removed'}


class GetOrder:
    UNSUCCESS = {'success': False, 'message': 'You should be authorised'}


class CreateOrder:
    SUCCESS_KEY = ["success", "name", "order"]
    UNSUCCESS = {'success': False, 'message': 'Ingredient ids must be provided'}
