from api import PetFriends
from settings import valid_email, valid_password


pf = PetFriends()


def test_get_api_key_for_valid_user(email=valid_email, password=valid_password):
    status, result = pf.get_api_key(email, password)
    assert status == 200
    assert 'key' in result


def test_get_all_pets_with_valid_key(filter=''):
    _, auth_key = pf.get_api_key(valid_email, valid_password)
    status, result = pf.get_list_of_pets(auth_key, filter)
    assert status == 200
    assert len(result['pets']) > 0


def test_add_new_pet_with_valid_data():
    _, auth_key = pf.get_api_key(valid_email, valid_password)
    status, result = pf.add_new_pet(
        auth_key,
        'Maya',
        'кот',
        '4',
        'images/cat.jpg'
    )

    assert status == 200
    assert result['name'] == 'Maya'


def test_update_pet_info():

    _, auth_key = pf.get_api_key(valid_email, valid_password)

    _, my_pets = pf.get_list_of_pets(auth_key, "my_pets")

    pet_id = my_pets['pets'][0]['id']

    status, result = pf.update_pet_info(
        auth_key,
        pet_id,
        'Барсик',
        'кот',
        '5'
    )

    assert status == 200
    assert result['name'] == 'Барсик'


def test_delete_pet():

    _, auth_key = pf.get_api_key(valid_email, valid_password)

    _, my_pets = pf.get_list_of_pets(auth_key, "my_pets")

    pet_id = my_pets['pets'][0]['id']

    status, _ = pf.delete_pet(auth_key, pet_id)

    assert status == 200


def test_get_api_key_for_invalid_password():

    status, result = pf.get_api_key(valid_email, '123456')

    assert status == 403


def test_get_api_key_for_invalid_email():

    status, result = pf.get_api_key('12345@gmail.com', valid_password)

    assert status == 403


def test_get_api_key_with_empty_password():

    status, result = pf.get_api_key(valid_email, '')

    assert status == 403


def test_get_api_key_with_empty_email():

    status, result = pf.get_api_key('', valid_password)

    assert status == 403


# def test_add_new_pet_without_photo():
#
#     _, auth_key = pf.get_api_key(valid_email, valid_password)
#
#     status, result = pf.add_new_pet(
#         auth_key,
#         'Barsik',
#         'cat',
#         '3',
#         ''
#     )
#
#     assert status == 400
def test_add_new_pet_with_letter_age():

    _, auth_key = pf.get_api_key(valid_email, valid_password)

    status, result = pf.add_new_pet(
        auth_key,
        'Tom',
        'cat',
        'abc',
        'images/cat.jpg'
    )

    assert status == 200
    assert result['age'] == 'abc'














