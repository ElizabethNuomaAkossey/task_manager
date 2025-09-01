from db import tasks

def save_task(task):
    # save task to database
    tasks.insert_one(task)
    # return response
    return True


def delete_task(id):
    # delete task from database
    tasks.delete_one({"_id":id})
    # return response
    return True


def get_tasks():
    # get all task from database
    all_tasks = tasks.find()
    # return response
    return all_tasks


def update_task(id,update):
    # update task in database
    tasks.update_one({"_id":id}, {"$set":update})
    # return response
    return True

