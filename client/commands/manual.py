from utils import *
from configs import upload as up 
from decorators import *
from models.media import MediaTypes
from models.media import Media
from models.enums.post_types import PostTypes

@bot.command("upload")
@authed
@loggedin
async def upload(ctx : commands.Context, usr : str, caption : str = None):
    acc = running.get(usr) or await root.get_account(usr.lower())
    user = await root.get_user(usr.lower())
    def check(msg):return msg.author == ctx.author and msg.channel == ctx.channel
    if not ctx.message.attachments:return
    if not caption:
            await ctx.reply(content="Type out the caption for the post (Type 'Stop' to cancel)");msg = await bot.wait_for("message", check=check);com = msg.content
            if com.lower() == 'stop':return await ctx.send('Command Received. Stopping Process.')
            else:caption=com
    try:

        url  =ctx.message.attachments[0].url
        thumbnail = None
        video_url = None
        url = up(url)["secure_url"]
        if "mp4" in url:
            media_type = MediaTypes.REEL
            video_url = url
            thumbnail = get_thumbnail(url)
        else:
            media_type = MediaTypes.PIC
            thumbnail = url

        media = Media(pk=generate_random_string(35),
        caption=caption,like_count=0, 
        comment_count=0, 
        taken_at=1,
        thumbnail_url=thumbnail,
        video_url=video_url,
        media_type=media_type,
        user=user,
        post_type=PostTypes.SAVED
        )

        acc.posts.insert(0, media)
        await root.update_account(acc)
        return await ctx.reply("Your video has successfully been uploaded and queued next.") if media_type==MediaTypes.REEL else await ctx.reply("Your photo has successfully been uploaded and queued next.")
    except Exception as e:
        traceback.print_exc()
        await ctx.reply("Error: Unable to upload post.")


@bot.command("post")
@authed
@loggedin
async def post(ctx : commands.Context, usr : str, caption : str = None):
    acc : Client = await root.get_account(usr.lower())
    user = await root.get_user(usr.lower())
    def check(msg):return msg.author == ctx.author and msg.channel == ctx.channel
    if not ctx.message.attachments:return
    if not caption:
            await ctx.reply(content="Type out the caption for the post (Type 'Stop' to cancel)");msg = await bot.wait_for("message", check=check);com = msg.content
            if com.lower() == 'stop':return await ctx.send('Command Received. Stopping Process.')
            else:caption=com
    try:

        url  =ctx.message.attachments[0].url
        thumbnail = None
        video_url = None
        url = up(url)["secure_url"]
        if "mp4" in url:
            media_type = MediaTypes.REEL
            video_url = url
            thumbnail = get_thumbnail(url)
        else:
            media_type = MediaTypes.PIC
            thumbnail = url

        media = Media(pk=generate_random_string(35),
        caption=caption,like_count=0, 
        comment_count=0, 
        taken_at=1,
        thumbnail_url=thumbnail,
        video_url=video_url,
        media_type=media_type,
        user=user,
        post_type=PostTypes.SAVED
        )
        
        await ctx.send("Posting...")
        result = await acc.manual_upload(media)
        link = result.code
        return await ctx.reply(f"Your video has successfully been successfully posted.\n-\nLink: https://instagram.com/p/{link}") if media_type==MediaTypes.REEL else await ctx.reply(f"Your photo has successfully been posted.\n-\nLink: https://instagram.com/p/{link}")
    except InvalidAspectRatio:
        await ctx.reply("This piece of media has an incompatible aspect ratio!")
    except Exception as e:
        traceback.print_exc()
        await ctx.reply("Error: Unable to upload post.")


