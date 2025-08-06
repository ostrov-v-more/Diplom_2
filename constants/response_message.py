

class CreateUser:
    UNSUCCESS = {'success': False, 'message': 'Email, password and name are required fields'}


class ChangeUser:
    UNSUCCESS = {"success": False, "message": "You should be authorised"}


class LoginUser:
    UNSUCCESS = {"success": False, "message":"email or password are incorrect"}


class DeleteUser:
    SUCCESS = {'success': True, 'message': 'User successfully removed'}


class GetOrder:
    UNSUCCESS = {'success': False, 'message': 'You should be authorised'}
