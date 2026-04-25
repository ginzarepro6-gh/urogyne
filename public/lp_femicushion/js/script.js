//リンク先のズレ対策
$(function () {
  function pagelink(heightnum) {
    var headerHight = heightnum;
    $("a.anchorlink").click(function () {
      var href = $(this).attr("href");
      var target = $(href == "#" || href == "" ? "body" : href);
      var position = target.offset().top - headerHight;
      $("html, body").animate({
        scrollTop: position
      }, 500, "swing");
      //return false;
    });
    /* outpagelink */
    var url = $(location).attr("href");
    if (url.indexOf("?id=") == -1) {

    } else {
      var url_sp = url.split("?id=");
      var hash = "#" + url_sp[url_sp.length - 1];
      var target2 = $(hash);
      var position2 = target2.offset().top - headerHight;
      $("html, body").animate({
        scrollTop: position2
      }, 500, "swing");
    }
  }
  //スマホ対応
  var windowWidth = $(window).width();
  var windowSm = 641;
  var windowTab = 769;
  if (windowWidth <= windowSm) {
    //横幅767px以下のとき（タブレット、スマホ）に行う処理を書く
    pagelink(90); //タブレット以下の高さを入れてね！
  } else if (windowWidth <= windowTab) {
    pagelink(90); //タブレット以下の高さを入れてね！
  } else {
    pagelink(0);
  }
});

//スムーススクロール起動
smoothScroll.init();

//TOPへ戻るボタン

$(function () {
  var showFlag = false;
  var topBtn = $('.return-top');
  topBtn.css('right', '-200px');
  var showFlag = false;
  //スクロールが100に達したらボタン表示
  $(window).scroll(function () {
    if ($(this).scrollTop() > 100) {
      if (showFlag == false) {
        showFlag = true;
        topBtn.stop().animate({
          'right': '5%'
        }, 200);
      }
    } else {
      if (showFlag) {
        showFlag = false;
        topBtn.stop().animate({
          'right': '-200px'
        }, 200);
      }
    }
  });
});

//画像on off切り替え
$(function () {
  $('a img').hover(function () {
    $(this).attr('src', $(this).attr('src').replace('_off', '_on'));
  }, function () {
    if (!$(this).hasClass('currentPage')) {
      $(this).attr('src', $(this).attr('src').replace('_on', '_off'));
    }
  });
});

$(function () {
  var $setElem = $('.switch'),
    pcName = '_pc', //PC版のファイル名
    spName = '_sp', //スマホ版のファイル名
    replaceWidth = 640; //切り替える画面サイズ

  $setElem.each(function () {
    var $this = $(this);

    function imgSize() {
      var windowWidth = parseInt($(window).width());
      if (windowWidth >= replaceWidth) {
        $this.attr('src', $this.attr('src').replace(spName, pcName)).css({
          visibility: 'visible'
        });
      } else if (windowWidth < replaceWidth) {
        $this.attr('src', $this.attr('src').replace(pcName, spName)).css({
          visibility: 'visible'
        });
      }
    }
    $(window).resize(function () {
      imgSize();
    });
    imgSize();
  });
});

//slick
/*
$(function () {
  $('.dr-other__list').slick({
    infinite: true,
    dots: true,
    slidesToShow: 2,
    slidesToScroll: 2,
    responsive: [{
      breakpoint: 768,
      settings: {
        slidesToShow: 1,
        slidesToScroll: 1,
      }
    }]
  });
});
*/

