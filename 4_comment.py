import uuid

class Comment:
  def __init__(self, comment_text, author):
    self.id = uuid.uuid4()
    self.comment_text = comment_text
    self.author = author
    self.is_deleted = False
    self.replies: list["Comment"] = []

  def add_reply(self, reply: "Comment"):
    self.replies.append(reply)

  def remove_reply(self):
    self.is_deleted = True
    self.author = ''
    self.comment_text = 'Цей коментар було видалено.'

  def display(self, indent=0):
    prefix = " " * 4 * indent

    print(prefix + self.author + (": " if not self.is_deleted else "") + self.comment_text)

    for r in self.replies:
      r.display(indent + 1)

  
if __name__ == "__main__":
  root_comment = Comment("Яка чудова книга!", "Бодя")
  reply1 = Comment("Книга повне розчарування :(", "Андрій")
  reply2 = Comment("Що в ній чудового?", "Марина")

  root_comment.add_reply(reply1)
  root_comment.add_reply(reply2)

  reply1_1 = Comment("Не книжка, а перевели купу паперу ні нащо...", "Сергій")
  reply1.add_reply(reply1_1)

  reply1_1_1 = Comment("Згоден.", "Артем")
  reply1_1.add_reply(reply1_1_1)

  reply1.remove_reply()

  root_comment.display()