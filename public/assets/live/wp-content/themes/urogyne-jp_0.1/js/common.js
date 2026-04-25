(function ($) {
$(function () {
  $(".hamburger").click(function () {
    var hamburger_active = $(this).attr("data-active") == "true" ? $(".hamburger,.sideNavi__menu").attr("data-active", "false") : $(".hamburger,.sideNavi__menu").attr("data-active", "true");
  });
  $(".sideNavi__menu__lower__item").on("click", function () {
    $(".hamburger,.sideNavi__menu").attr("data-active", "false");
  });
  $(document).ready(function () {
    $(".mainVis__slider").slick({ vertical: true, arrows: false, autoplay: true, dots: true });
    var windowWidth = $(window).width();
    var windowSm = 768;
    /*
    if (windowWidth <= windowSm) {
      $(".sideNavi__menu__trigger").click(function () {
        var hamburger_active = $(this).attr("data-active") == "true" ? $(this).attr("data-active", "false") : $(this).attr("data-active", "true");
        $(this).children(".sideNavi__menu__lower").slideToggle(500);
      });
    }
    */
    var pagetop = $(".pagetop");
    $(window).scroll(function () {
      if ($(this).scrollTop() > 100) {
        pagetop.fadeIn();
      } else {
        pagetop.fadeOut();
      }
    });
    pagetop.click(function () {
      $("body, html").animate({ scrollTop: 0 }, 500);
      return false;
    });
  });
  $('a[href*="#"]').click(function (e) {
    var windowWidth = $(window).width();
    var windowSm = 768;
    var target = $(this.hash === "" ? "html" : this.hash);
    if (target.length) {
      e.preventDefault();
      //var headerHeight = $(".header").outerHeight();
      var headerHeight = 20;
      if (windowWidth <= windowSm) {
        var headerHeight = 120;
      }
      var position = target.offset().top - headerHeight;
      $("html, body").animate({ scrollTop: position }, 500, "swing");

      if (!target.is("html")) {
        // URLにハッシュを含める
        history.pushState(null, "", this.hash);
      }
    }
  });
  $(".checkList__list__item--question[data-toggle]").on("click", function () {
    $(this).next().slideToggle();
    if ($(this).attr("data-toggle") === "true") {
      $(this).attr("data-toggle", "false");
    } else {
      $(this).attr("data-toggle", "true");
    }
  });
  $(".table__toggle").on("click", function () {
    $(this).prev().slideToggle();
    if ($(this).attr("data-toggle") === "true") {
      $(this).attr("data-toggle", "false");
      $(this).text("一覧を見る");
    } else {
      $(this).attr("data-toggle", "true");
      $(this).text("一覧を閉じる");
    }
  });
  $(window).on("load resize", function () {
    $(".contents__img").each(function () {
      var imageWrapWidth = $(this).width();
      var imageElement = $(this).children("img");
      if (imageElement.width() < imageWrapWidth) {
        imageElement.css({ width: "100%", height: "auto" });
      } else {
        imageElement.css({ width: "auto", height: "100%" });
      }
    });
  });


  $(".ac").on("click", function () {
    $(this).next().slideToggle();
    $(this).toggleClass("active");
  });

});
})(jQuery);
